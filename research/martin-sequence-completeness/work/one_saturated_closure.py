"""Direct max10 active-one-saturated bidirectional period search.

Reuse processed source states; no new insertion after the initial seed list.
The pruning preserves reduced-core reachability, not all inert ten-vertex states.
"""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
import heapq
from itertools import permutations
import json
from pathlib import Path
import time

from barnes_target import STANDARD_PARAMETER,transform_template
from signed_reflection_closure import reflections
from signed_star_period import canonical,decode,contraction,FULL
from star_triangle_orbit import change_factor
import weighted_symmetry as symmetry

WORK=Path(__file__).resolve().parent


def gamma(row):return tuple((tuple(form),power) for form,power in row['gamma_potential'])


def permutation_intersection(states):
    """Compare completed origin components in all six common parameter frames."""
    source={canonical(decode(row['edges'])):(index,gamma(row))
            for index,row in enumerate(states) if row['side']==0}
    checked=0;matches=[];nonunit=[]
    for index,row in enumerate(states):
        if row['side']!=1:continue
        graph=decode(row['edges'])
        for order in permutations(range(3)):
            parameters=tuple(STANDARD_PARAMETER[i] for i in order)
            transformed=transform_template(graph,parameters)
            key=canonical(transformed);checked+=1
            if key not in source:continue
            other,potential=source[key]
            transformed_gamma=tuple(sorted((tuple(sum(form[i]*parameters[i][j] for i in range(3))
                            for j in range(3)),power) for form,power in gamma(row)))
            record={'source_state':other,'target_state':index,'parameter_permutation':order,
                    'vertex_mapping':symmetry.isomorphism(transformed,decode(states[other]['edges']))}
            if potential==transformed_gamma:matches.append(record)
            else:nonunit.append({**record,'source_gamma':potential,'target_gamma':transformed_gamma})
    return {'transformed_target_state_checks':checked,'equal_gamma_match':matches,'unequal_gamma_graph_match':nonunit}


def main(args):
    started=time.monotonic();source_metadata=[]
    def read(name):
        raw=(WORK/name).read_bytes()
        source_metadata.append({'name':name,'sha256':sha256(raw).hexdigest()})
        return json.loads(gzip.decompress(raw))
    census=read('one-saturated-insertion.json.gz')
    base=read('signed-star-period-two_saturated-10.json.gz')
    alternating=read('alternating-star-exposure-40000.json.gz')
    states=[];seen=[{},{}];graph_gamma=[{},{}];queues=[[],[]];conflicts=[]
    counts=Counter();processed=[0,0];inserted_seed=[0,0];cached=[0,0]
    hit=None;reduced=[];stop=None
    roots=[decode(row['initial_edges']) for row in census['root']]
    rootkeys=[canonical(graph) for graph in roots]
    endpoints=[]
    for graph in roots:
        targets={}
        for order in permutations(range(3)):
            transformed=transform_template(graph,tuple(STANDARD_PARAMETER[i] for i in order))
            targets.setdefault(canonical(transformed),(order,transformed))
        endpoints.append(targets)
    symmetry.nonnegative=lambda value:True

    def insert(graph,potential,side,parent,move,anchor=None,enqueue=True):
        nonlocal hit,stop
        assert len(graph)<=10 and all(symmetry.degree(graph,u)==FULL for u in graph)
        key=canonical(graph);pair=(key,potential)
        if pair in seen[side]:return seen[side][pair],False
        if key in graph_gamma[side] and graph_gamma[side][key]!=potential:
            conflicts.append({'side':side,'parent':parent,'move':move,'old_gamma':graph_gamma[side][key],'gamma':potential})
            stop='gamma_conflict'
        index=len(states)
        row={'side':side,'edges':symmetry.encode(graph),'gamma_potential':potential,'parent':parent,'move':move}
        if anchor is not None:row['source_anchor']=anchor
        states.append(row);seen[side][pair]=index;graph_gamma[side][key]=potential
        if enqueue:heapq.heappush(queues[side],(len(graph),index))
        if pair in seen[1-side]:hit={'kind':'bidirectional_equal_gamma','state':[index,seen[1-side][pair]]}
        elif key in endpoints[1-side] and not potential:
            order,target=endpoints[1-side][key]
            hit={'kind':'opposite_permuted_root','state':index,'parameter_permutation':order,
                 'vertex_mapping':symmetry.isomorphism(graph,target)}
        if len(graph)<10 and key!=rootkeys[side]:
            reduced.append(index)
            print(json.dumps({'event':'new_reduced_core','side':side,'index':index,'vertices':len(graph),'gamma':potential}),flush=True)
        return index,True

    for index,row in enumerate(base['state']):
        _,fresh=insert(decode(row['edges']),gamma(row),0,None,{'kind':'retained_processed_state'},
                       {'artifact':'signed-star-period-two_saturated-10.json.gz','state_index':index},False)
        assert fresh;cached[0]+=1
    offset=alternating['known_closed_reduction_states']
    pending={job[2] for job in alternating['queue']}
    for index in alternating['new_lower_state_index']:
        assert index not in pending
        row=alternating['new_state'][index-offset]
        assert len(decode(row['edges']))==10
        _,fresh=insert(decode(row['edges']),gamma(row),0,None,{'kind':'retained_processed_state'},
                       {'artifact':'alternating-star-exposure-40000.json.gz','global_state_index':index},False)
        assert fresh;cached[0]+=1
    assert cached[0]==3114
    rootindex=[seen[0][(rootkeys[0],())],None]
    rootindex[1],_=insert(roots[1],(),1,None,{'kind':'initial_target_core'})
    for side,row in enumerate(census['root']):
        for candidate_index,candidate in enumerate(row['candidate']):
            if not candidate['active']:continue
            _,fresh=insert(decode(candidate['edges']),gamma(candidate),side,rootindex[side],
                {**candidate['move'],'census_candidate_index':candidate_index,'profile':candidate['profile'],
                 'saturation_count':candidate['saturation_count']})
            inserted_seed[side]+=fresh
    print(json.dumps({'event':'seeded','cached':cached,'new_unique_seed':inserted_seed,
                      'states':len(states),'queued':list(map(len,queues)),'seconds':time.monotonic()-started}),flush=True)
    while any(queues) and hit is None and not reduced and stop is None:
        if time.monotonic()-started>=args.seconds or len(states)-sum(cached)>=args.limit:
            stop='state_or_time_limit';break
        # Process nine-vertex reductions before any ten-vertex work; balance origins.
        available=[side for side in range(2) if queues[side]]
        side=min(available,key=lambda side:(queues[side][0][0],processed[side]))
        _,index=heapq.heappop(queues[side]);row=states[index]
        graph=decode(row['edges']);potential=gamma(row)
        moves=[]
        for center in graph:
            result=contraction(graph,center)
            if result is not None:moves.append(result)
        moves.extend(reflections(graph))
        moves.extend((updated,(),(),{'kind':'twist',**move}) for updated,move in symmetry.compensated_twists(graph))
        for updated,numerator,denominator,move in moves:
            counts[f'{side}:{move["kind"]}']+=1
            insert(updated,change_factor(potential,numerator,denominator),side,index,move)
            if hit is not None or reduced or stop is not None:break
        processed[side]+=1
        if sum(processed)%1000==0:
            print(json.dumps({'event':'progress','processed':processed,'states':len(states),'queued':list(map(len,queues)),
                              'seconds':time.monotonic()-started}),flush=True)
    if reduced and hit is None:stop='new_reduced_core_requires_assessment'
    result={'purpose':'Direct max10 active-one-saturated initial-insertion period closure from both roots',
        'identity':[31,3,35,1],'sources':source_metadata,'parameter_domain':'a,b,c>0',
        'maximum_vertices':10,'new_insertions':'initial roots only; active exact-one on both and target >=2',
        'pruning_note':'one-saturated-pruning.md','cached_processed_state_count':cached,
        'cached_path_caveat':'510 lower anchors were discovered by an earlier two-auxiliary path; no replay or new >10 work here',
        'ordered_selection_count':138,'unordered_profile_count':26,'new_unique_seed_count':inserted_seed,
        'state_limit':args.limit,'time_limit':args.seconds,'state_count':len(states),'processed':processed,
        'queue':[list(queue) for queue in queues],'exhausted':not any(queues) and hit is None,
        'stopped':stop,'hit':hit,'new_reduced_state_index':reduced,'gamma_conflict':conflicts,
        'move_count':dict(counts),'elapsed_seconds':time.monotonic()-started,'state':states}
    result['permutation_intersection']=permutation_intersection(states)
    if result['hit'] is None and result['permutation_intersection']['equal_gamma_match']:
        result['hit']={'kind':'permuted_bidirectional_equal_gamma',
                       **result['permutation_intersection']['equal_gamma_match'][0]}
        result['exhausted']=False
    result['elapsed_seconds_including_permutation_check']=time.monotonic()-started
    with gzip.open(WORK/'one-saturated-closure.json.gz','wt') as stream:json.dump(result,stream,separators=(',',':'))
    print(json.dumps({key:value for key,value in result.items() if key not in {'state','queue','gamma_conflict'}}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--seconds',type=int,default=180)
    parser.add_argument('--limit',type=int,default=30000)
    main(parser.parse_args())
