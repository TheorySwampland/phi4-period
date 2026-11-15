"""At most two marked twist exposures on the 38 targeted two-star seeds.

Stage 1 contains exactly one center; stage 2 contains the other center.
Role colors and the first exposed role are retained until stage 2 finishes.
No unrestricted eleven-vertex twist queue or additional insertion is used.
"""

import argparse
from collections import Counter
import gzip
from hashlib import sha256
import heapq
from itertools import combinations,permutations
import json
from pathlib import Path
import time

import networkx as nx
import pynauty

from barnes_target import transform_template,STANDARD_PARAMETER
from chamber_reflection_probe import cut_readback
from exceptional_pair import first_reduction,load_graphs
from signed_reflection_closure import reflections
from signed_star_period import canonical,decode,contraction,FULL
from star_triangle_orbit import change_factor
import weighted_symmetry as symmetry


WORK=Path(__file__).resolve().parent
BASE=WORK/'signed-star-period-two_saturated-10.json.gz'
SEED=WORK/'two-star-targeted.json.gz'


def gamma(row):return tuple((tuple(form),count) for form,count in row['gamma_potential'])


def marked_canonical(graph,roles):
    nodes=sorted(graph);position={u:i for i,u in enumerate(nodes)}
    adjacency={i:[] for i in range(len(nodes))};colors={}
    for u in nodes:
        role='old' if u==roles[0] else 'new' if u==roles[1] else 'ordinary'
        colors.setdefault(('vertex',role),set()).add(position[u])
    for index,(u,v,data) in enumerate(graph.edges(data=True),len(nodes)):
        a,b=position[u],position[v]
        adjacency[index]=[a,b];adjacency[a].append(index);adjacency[b].append(index)
        colors.setdefault(('edge',data['weight']),set()).add(index)
    item=pynauty.Graph(number_of_vertices=len(adjacency),adjacency_dict=adjacency,
                       vertex_coloring=[colors[color] for color in sorted(colors)])
    return tuple((color,len(colors[color])) for color in sorted(colors)),pynauty.certificate(item)


def exposure_twists(graph,required,forbidden,audit):
    """Apply role restrictions before any labeled-output deduplication."""
    nodes=sorted(graph);seen=set()
    for boundary in combinations(nodes,4):
        if not required.issubset(boundary) or forbidden.intersection(boundary):continue
        boundary_set=set(boundary)
        components=sorted(tuple(sorted(part)) for part in nx.connected_components(graph.subgraph(set(nodes)-boundary_set)))
        if len(components)<2:continue
        audit['separator']+=1
        for mask in range(1,(1<<len(components))-1):
            if not mask&1:continue
            side={u for i,part in enumerate(components) if mask>>i&1 for u in part}
            for order in (boundary,(boundary[0],boundary[2],boundary[1],boundary[3]),
                          (boundary[0],boundary[3],boundary[1],boundary[2])):
                a,b,c,d=order;sigma={a:b,b:a,c:d,d:c}
                degrees=[]
                for u in order:
                    value=(0,0,0)
                    for v in side:value=symmetry.add(value,symmetry.edge_weight(graph,u,v))
                    degrees.append(value)
                t=symmetry.half(symmetry.add(symmetry.sub(degrees[0],degrees[1]),symmetry.sub(degrees[2],degrees[3])))
                w=symmetry.half(symmetry.sub(symmetry.sub(degrees[0],degrees[1]),symmetry.sub(degrees[2],degrees[3])))
                updated=nx.Graph();updated.add_nodes_from(nodes)
                for u,v,data in graph.edges(data=True):
                    if u in side and v in boundary_set:v=sigma[v]
                    elif v in side and u in boundary_set:u=sigma[u]
                    updated.add_edge(u,v,weight=data['weight'])
                for u,v,delta in ((a,c,t),(b,d,symmetry.neg(t)),(a,d,w),(b,c,symmetry.neg(w))):
                    value=symmetry.add(symmetry.edge_weight(updated,u,v),delta)
                    if any(value):updated.add_edge(u,v,weight=value)
                    elif updated.has_edge(u,v):updated.remove_edge(u,v)
                audit['formal_twist']+=1
                key=tuple(sorted((min(u,v),max(u,v),data['weight']) for u,v,data in updated.edges(data=True)))
                if key in seen:continue
                seen.add(key)
                yield updated,{'kind':'twist','boundary_order':order,'interior_side':sorted(side),
                               'shift_ac_minus_bd':t,'shift_ad_minus_bc':w}


def main(args):
    started=time.monotonic()
    base_raw=BASE.read_bytes();seed_raw=SEED.read_bytes()
    base=json.loads(gzip.decompress(base_raw));seed=json.loads(gzip.decompress(seed_raw))
    assert seed['base_state_count']==len(base['state']) and not seed['queue'] and not seed['gamma_conflict']
    states=[{'graph':decode(row['edges']),'gamma_potential':gamma(row),'parent':row['parent'],
             'move':row['move'],'phase':'known_reduction'} for row in base['state']+seed['new_state']]
    source_count=len(states)
    reduction_seen={};graph_gamma={};known_graphs=set()
    for index,row in enumerate(states):
        key=canonical(row['graph']);potential=row['gamma_potential']
        reduction_seen[(key,potential)]=index;graph_gamma[key]=potential;known_graphs.add(key)
    contracted=set(reduction_seen)
    marked_seen={};heap=[];new_graphs=set();new_lower=[];conflicts=[]
    counts=Counter();processed=0;hit=None;hit_match=None;stopped=None;reduced_hit=None;partial_job=None
    previous=None
    if args.resume is not None:
        with gzip.open(args.resume,'rt') as stream:previous=json.load(stream)
        assert previous['hit'] is None and not previous['gamma_conflict']
        assert previous['base_sha256']==sha256(base_raw).hexdigest()
        assert previous['seed_sha256']==sha256(seed_raw).hexdigest()
        assert previous['known_closed_reduction_states']==source_count
        assert len(previous['seed'])==len(seed['seed'])
        for old in previous['new_state']:
            row={key:value for key,value in old.items() if key!='edges'}
            row['graph']=decode(old['edges']);row['gamma_potential']=gamma(old)
            if 'roles' in row:row['roles']=tuple(row['roles'])
            index=len(states);states.append(row)
            key=canonical(row['graph']);potential=row['gamma_potential']
            if key in graph_gamma:assert graph_gamma[key]==potential
            graph_gamma[key]=potential
            if key not in known_graphs:new_graphs.add(key)
            if row['phase']=='first_exposure':
                marked_seen[(marked_canonical(row['graph'],row['roles']),potential,row['first_role'])]=index
            else:reduction_seen[(key,potential)]=index
        heap=[tuple(job) for job in previous['queue']];heapq.heapify(heap)
        pending={job[2] for job in heap}
        for index in range(source_count,len(states)):
            if index not in pending:
                row=states[index];contracted.add((canonical(row['graph']),row['gamma_potential']))
        new_lower=list(previous['new_lower_state_index'])
        counts=Counter(previous['move_count']);processed=previous['processed_jobs']
    announced_profiles={states[index]['gamma_potential'] for index in new_lower}
    template=first_reduction(load_graphs()[35],1)
    targets={}
    for order in permutations(range(3)):
        parameters=tuple(STANDARD_PARAMETER[i] for i in order)
        target=transform_template(template,parameters)
        targets.setdefault(canonical(target),(order,target))
    symmetry.nonnegative=lambda value:True

    def check_graph(graph,potential,parent,move):
        nonlocal stopped
        assert all(symmetry.degree(graph,u)==FULL for u in graph)
        key=canonical(graph)
        if key in graph_gamma and graph_gamma[key]!=potential:
            conflicts.append({'parent':parent,'move':move,'gamma':potential,'old_gamma':graph_gamma[key]})
            stopped='gamma_conflict';return None
        graph_gamma[key]=potential
        if key not in known_graphs:new_graphs.add(key)
        return key

    def add_reduction(graph,potential,parent,move):
        nonlocal hit,hit_match,stopped,reduced_hit
        if args.total_record_limit is not None and len(states)>=args.total_record_limit:
            stopped='total_record_limit';return None
        key=check_graph(graph,potential,parent,move)
        if key is None:return None
        rkey=(key,potential)
        if rkey in reduction_seen:return reduction_seen[rkey]
        index=len(states)
        states.append({'graph':graph,'gamma_potential':potential,'parent':parent,'move':move,'phase':'reduction'})
        reduction_seen[rkey]=index
        stars=sum(len(graph[u])==3 for u in graph)
        priority=0 if len(graph)<=10 else 1 if stars else 2
        heapq.heappush(heap,(priority,-stars,index,'reduction'))
        if len(graph)<=10:
            new_lower.append(index)
            if len(graph)<=9 and args.stop_on_new_core:
                reduced_hit=index;stopped='new_reduced_core'
            if len(graph)<=9 or potential not in announced_profiles:
                announced_profiles.add(potential)
                print(json.dumps({'event':'new_lower_profile','index':index,'vertices':len(graph),
                                  'edges':graph.number_of_edges(),'gamma':potential,
                                  'lower_state_count':len(new_lower)}),flush=True)
            elif len(new_lower)%100==0:
                print(json.dumps({'event':'lower_state_count','count':len(new_lower)}),flush=True)
        if key in targets:
            counts['target_graph_match']+=1
            if not potential:
                order,target=targets[key]
                hit=index;hit_match={'parameter_permutation':order,'vertex_mapping':symmetry.isomorphism(graph,target)}
            else:counts['target_nonunit_gamma']+=1
        return index

    def add_marked(graph,potential,parent,move,roles,first_role):
        nonlocal stopped
        if args.total_record_limit is not None and len(states)>=args.total_record_limit:
            stopped='total_record_limit';return None
        key=check_graph(graph,potential,parent,move)
        if key is None:return None
        mkey=(marked_canonical(graph,roles),potential,first_role)
        if mkey in marked_seen:return marked_seen[mkey]
        index=len(states)
        states.append({'graph':graph,'gamma_potential':potential,'parent':parent,'move':move,
                       'phase':'first_exposure','roles':roles,'first_role':first_role})
        marked_seen[mkey]=index
        stars=sum(len(graph[u])==3 for u in graph)
        heapq.heappush(heap,(1,-stars,index,'marked'))
        return index

    def contract_once(index):
        row=states[index];graph=row['graph'];potential=row['gamma_potential']
        key=(canonical(graph),potential)
        if key in contracted:return
        contracted.add(key)
        if len(graph)<=4:return
        for center in graph:
            result=contraction(graph,center)
            if result is None:continue
            updated,alpha,beta,move=result
            counts['star_contraction']+=1
            add_reduction(updated,change_factor(potential,alpha,beta),index,move)

    seed_records=list(previous['seed']) if previous else []
    for number,entry in ([] if previous else enumerate(seed['seed'])):
        if len(states)-source_count>=args.limit or time.monotonic()-started>=args.seconds:
            stopped='limit_during_first_exposure';break
        index=entry['inserted_state'];graph=states[index]['graph']
        mapping={int(key):value for key,value in entry['representative_mapping'].items()}
        old=mapping[entry['blocked_center']]
        new=next(u for u in entry['marked_center_pair'] if u!=old)
        roles=(old,new)
        record={'seed_case':number,'state':index,'roles':roles,'stage1':[]}
        for first_role in (0,1):
            audit=Counter();outputs=0
            for updated,move in exposure_twists(graph,{roles[first_role]},{roles[1-first_role]},audit):
                counts['stage1_twist_output']+=1;outputs+=1
                move.update(exposure_stage=1,exposed_role=first_role)
                add_marked(updated,states[index]['gamma_potential'],index,move,roles,first_role)
            record['stage1'].append({'first_role':first_role,'separator_count':audit['separator'],
                                     'formal_twist_count':audit['formal_twist'],'output_count':outputs})
            counts['stage1_separator']+=audit['separator'];counts['stage1_formal_twist']+=audit['formal_twist']
        seed_records.append(record)
    print(json.dumps({'seed_cases':len(seed_records),'marked_first_stage_states':len(marked_seen),
                      'new_records':len(states)-source_count,'seconds':time.monotonic()-started}),flush=True)

    while heap and hit is None and stopped is None:
        if len(states)-source_count>=args.limit or time.monotonic()-started>=args.seconds:
            stopped='new_state_or_time_limit';break
        current_job=heapq.heappop(heap)
        _,_,index,kind=current_job
        row=states[index];graph=row['graph'];potential=row['gamma_potential']
        contract_once(index)
        if kind=='marked':
            other=1-row['first_role'];roles=row['roles'];audit=Counter()
            for updated,move in exposure_twists(graph,{roles[other]},set(),audit):
                counts['stage2_twist_output']+=1
                move.update(exposure_stage=2,exposed_role=other,roles=roles)
                add_reduction(updated,potential,index,move)
                if hit is not None:break
            counts['stage2_separator']+=audit['separator'];counts['stage2_formal_twist']+=audit['formal_twist']
        else:
            for updated,numerator,denominator,move in reflections(graph):
                counts['safe_four_star_reflection']+=1
                add_reduction(updated,change_factor(potential,numerator,denominator),index,move)
            if len(graph)<=10:
                for updated,move in symmetry.compensated_twists(graph):
                    counts['lower_vertex_signed_twist']+=1
                    add_reduction(updated,potential,index,{'kind':'twist',**move})
        if stopped=='total_record_limit':
            # A future resume repeats this partially processed job; graph/gamma
            # deduplication retains its accepted outputs without losing work.
            heapq.heappush(heap,current_job);partial_job=current_job;break
        processed+=1
        if processed%500==0:
            print(json.dumps({'processed_jobs':processed,'new_records':len(states)-source_count,
                              'new_weighted_graphs':len(new_graphs),'new_lower_states':len(new_lower),
                              'queue':len(heap),'seconds':time.monotonic()-started}),flush=True)
    chain=[];cursor=hit if hit is not None else reduced_hit
    while cursor is not None:
        row=states[cursor]
        chain.append({'edges':symmetry.encode(row['graph']),'gamma_potential':row['gamma_potential'],'move':row['move']})
        cursor=row['parent']
    chain.reverse()
    readback=cut_readback(chain,{'witness':['1/3','1/3','1/3']}) if chain else None
    result={'purpose':'At most two alternating marked twist exposures followed by restricted reduction',
            'resume_source':args.resume.name if args.resume else None,
            'base_source':BASE.name,'base_sha256':sha256(base_raw).hexdigest(),
            'seed_source':SEED.name,'seed_sha256':sha256(seed_raw).hexdigest(),
            'known_closed_reduction_states':source_count,'source_marked_seed_count':len(seed['seed']),
            'seed':seed_records,'stage1_rule':'contains exactly one ordered marked role',
            'stage2_rule':'contains the other role; it may also contain the first',
            'reduction_rule':'contractions first; safe reflections; signed twists only at <=10 vertices; no insertion',
            'new_record_count':len(states)-source_count,'marked_first_stage_count':len(marked_seen),
            'new_weighted_graph_count':len(new_graphs),'processed_jobs':processed,'queue':heap,
            'new_lower_state_index':new_lower,'move_count':dict(counts),'gamma_conflict':conflicts,
            'stopped':stopped,'new_record_limit':args.limit,'time_limit':args.seconds,'elapsed_seconds':time.monotonic()-started,
            'total_record_limit':args.total_record_limit,'partial_job':partial_job,
            'total_elapsed_seconds':(previous.get('total_elapsed_seconds',previous['elapsed_seconds']) if previous else 0)+time.monotonic()-started,
            'hit':hit,'hit_match':hit_match,'new_reduced_core':reduced_hit,
            'stop_on_new_core':args.stop_on_new_core,'cut_readback':readback,'chain':chain,
            'new_state':[{'edges':symmetry.encode(row['graph']),**{key:value for key,value in row.items() if key!='graph'}}
                         for row in states[source_count:]]}
    suffix=f'-{args.limit}' if previous else ''
    with gzip.open(WORK/f'alternating-star-exposure{suffix}.json.gz','wt') as stream:
        json.dump(result,stream,separators=(',',':'))
    metadata={key:value for key,value in result.items() if key not in {'new_state','seed','chain','queue','gamma_conflict','cut_readback','new_lower_state_index'}}
    metadata['new_lower_state_count']=len(new_lower)
    print(json.dumps(metadata),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--limit',type=int,default=15000)
    parser.add_argument('--seconds',type=int,default=150)
    parser.add_argument('--resume',type=Path)
    parser.add_argument('--stop-on-new-core',action='store_true')
    parser.add_argument('--total-record-limit',type=int)
    main(parser.parse_args())
