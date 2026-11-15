"""Add safe four-star reflections to a saved signed period orbit.

Only new reflections are scanned on old states. Newly generated states are
closed under signed twists, safe reflections, and signed-safe contractions.
"""

import argparse
from collections import Counter,deque
import gzip
from hashlib import sha256
import json
from pathlib import Path
import time

from exceptional_pair import first_reduction,load_graphs
from signed_star_period import canonical,decode,contraction,strictly_positive,HALF,FULL
from star_triangle_orbit import change_factor
import weighted_symmetry as symmetry


WORK=Path(__file__).resolve().parent


def gamma(row):
    return tuple((tuple(form),count) for form,count in row['gamma_potential'])


def reflections(graph):
    for center in sorted(graph):
        neighbors=sorted(graph[center])
        if len(neighbors)!=4:continue
        for second in range(1,4):
            order=[neighbors[0],neighbors[second],*(u for u in neighbors[1:] if u!=neighbors[second])]
            a,b,c,d=order
            old=[symmetry.edge_weight(graph,center,u) for u in order]
            new=[symmetry.sub(HALF,old[j]) for j in (1,0,3,2)]
            if not all(strictly_positive(value) for value in (*old,*new)):continue
            delta=symmetry.sub(HALF,symmetry.add(old[0],old[1]))
            if not any(delta):continue
            updated=graph.copy()
            for u,value in zip(order,new):updated.add_edge(center,u,weight=value)
            for u,v,change in ((a,b,symmetry.neg(delta)),(c,d,delta)):
                value=symmetry.add(symmetry.edge_weight(updated,u,v),change)
                if any(value):updated.add_edge(u,v,weight=value)
                elif updated.has_edge(u,v):updated.remove_edge(u,v)
            assert all(symmetry.degree(updated,u)==FULL for u in updated)
            yield updated,old,new,{'kind':'signed_four_star_reflection','center':center,
                'neighbor_order':order,'old_spoke':old,'new_spoke':new,'delta':delta,
                'gamma_convention':'Gamma(old spoke)/Gamma(new spoke)'}


def main(args):
    started=time.monotonic()
    source_bytes=args.source.read_bytes()
    baseline=json.loads(gzip.decompress(source_bytes))
    states=baseline['state']
    base_count=len(states)
    seen={canonical(decode(row['edges'])):index for index,row in enumerate(states)}
    assert len(seen)==base_count
    target=first_reduction(load_graphs()[35],1)
    target_key=canonical(target)
    symmetry.nonnegative=lambda value:True
    queue=deque()
    base_cursor=0
    processed_new=0
    counts=Counter()
    conflicts=[]
    hit=None
    stopped=None

    def insert(graph,potential,parent,move):
        nonlocal hit
        assert all(symmetry.degree(graph,u)==FULL for u in graph)
        key=canonical(graph)
        if key in seen:
            old=seen[key]
            if potential!=gamma(states[old]):
                conflicts.append({'old':old,'parent':parent,'move':move,'gamma':potential,'old_gamma':gamma(states[old])})
            return
        index=len(states)
        states.append({'edges':symmetry.encode(graph),'gamma_potential':potential,'parent':parent,'move':move})
        seen[key]=index;queue.append(index)
        if key==target_key:hit=index

    while hit is None and (base_cursor<base_count or queue):
        if len(states)-base_count>=args.limit or time.monotonic()-started>=args.seconds:
            stopped='new_state_or_time_limit';break
        if base_cursor<base_count:
            index=base_cursor;base_cursor+=1
            moves=reflections(decode(states[index]['edges']))
        else:
            index=queue.popleft();processed_new+=1
            graph=decode(states[index]['edges'])
            moves=list(reflections(graph))
            moves.extend((updated,(),(),{'kind':'twist',**move}) for updated,move in symmetry.compensated_twists(graph))
            if len(graph)>4:
                for center in graph:
                    result=contraction(graph,center)
                    if result is not None:
                        updated,alpha,beta,move=result
                        moves.append((updated,alpha,beta,move))
        potential=gamma(states[index])
        for graph,numerator,denominator,move in moves:
            counts[move['kind']]+=1
            insert(graph,change_factor(potential,numerator,denominator),index,move)
            if hit is not None:break
        if (base_cursor+processed_new)%500==0:
            print(json.dumps({'base_scanned':base_cursor,'new_states':len(states)-base_count,
                              'new_processed':processed_new,'seconds':time.monotonic()-started}),flush=True)
    chain=[];cursor=hit
    while cursor is not None:
        row=states[cursor]
        chain.append({key:row[key] for key in ('edges','gamma_potential','move')})
        cursor=row['parent']
    result={'purpose':'Signed weighted PERIOD closure after adding four-star reflections',
            'source':args.source.name,'source_sha256':sha256(source_bytes).hexdigest(),
            'base_state_count':base_count,'base_scanned':base_cursor,'new_state_count':len(states)-base_count,
            'new_processed':processed_new,'queue':list(queue),'hit':hit,
            'hit_gamma_factor_is_one':hit is not None and not gamma(states[hit]),
            'stopped':stopped,'new_state_limit':args.limit,'time_limit':args.seconds,
            'gamma_conflict':conflicts,'move_count':dict(counts),'elapsed_seconds':time.monotonic()-started,
            'chain':list(reversed(chain)),
            'target_mapping':symmetry.isomorphism(decode(states[hit]['edges']),target) if hit is not None else None,
            'new_state':states[base_count:]}
    with gzip.open(WORK/'signed-reflection-period.json.gz','wt') as stream:
        json.dump(result,stream,separators=(',',':'))
    print(json.dumps({key:value for key,value in result.items() if key not in {'new_state','chain','queue','gamma_conflict'}}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path,default=WORK/'signed-star-period-two_saturated-10.json.gz')
    parser.add_argument('--limit',type=int,default=30000)
    parser.add_argument('--seconds',type=int,default=180)
    main(parser.parse_args())
