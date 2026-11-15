"""Four-neighbor star reflection and closure from a saved symbolic orbit.

The local move swaps the two opposite transition multiplicities D12,D34.
No Martin sequence prefix is evaluated.
"""

import argparse
from collections import Counter, deque
import gzip
import json
from pathlib import Path
import time

import networkx as nx
import star_triangle_orbit

from star_triangle_orbit import canonical, change_factor, remove_star
from weighted_symmetry import add, sub, neg, nonnegative, edge_weight, degree, compensated_twists, encode, isomorphism


WORK = Path(__file__).resolve().parent
HALF = (2,2,2)
FULL = (4,4,4)


def decode(edges):
    graph=nx.Graph()
    for u,v,value in edges:
        graph.add_edge(u,v,weight=tuple(value))
    return graph


def factor(row):
    return tuple((tuple(form),count) for form,count in row['factor'])


def reflections(graph, half=HALF):
    for center in sorted(graph):
        adjacent=sorted(graph[center])
        if len(adjacent)!=4:
            continue
        spoke=[edge_weight(graph,center,u) for u in adjacent]
        if not all(nonnegative(sub(half,value)) for value in spoke):
            continue
        for index in range(1,4):
            ordered=[adjacent[0],adjacent[index],*(u for u in adjacent[1:] if u!=adjacent[index])]
            a,b,c,d=ordered
            weights=[edge_weight(graph,center,u) for u in ordered]
            delta=sub(half,add(weights[0],weights[1]))
            if not any(delta):
                continue
            first=sub(edge_weight(graph,a,b),delta)
            second=add(edge_weight(graph,c,d),delta)
            if not nonnegative(first) or not nonnegative(second):
                continue
            new_weights=[sub(half,weights[j]) for j in (1,0,3,2)]
            updated=graph.copy()
            for u,value in zip(ordered,new_weights):
                if any(value): updated.add_edge(center,u,weight=value)
                else: updated.remove_edge(center,u)
            for u,v,value in ((a,b,first),(c,d,second)):
                if any(value): updated.add_edge(u,v,weight=value)
                elif updated.has_edge(u,v): updated.remove_edge(u,v)
            assert all(degree(updated,u)==add(half,half) for u in updated)
            yield updated,new_weights,weights,{'kind':'four_star_reflection','center':center,
                'neighbor_order':ordered,'old_spoke':weights,'new_spoke':new_weights,
                'shift_12_minus_34':neg(delta)}


def main(args):
    started=time.monotonic()
    with gzip.open(args.source,'rt') as stream: baseline=json.load(stream)
    original_q=baseline.get('original_duplication_factor')
    half=(2*original_q,) if original_q is not None else HALF
    star_triangle_orbit.HALF=half
    star_triangle_orbit.FULL=add(half,half)
    states=baseline['state']
    base_count=len(states)
    previous=None
    if args.resume is not None:
        with gzip.open(args.resume,'rt') as stream: previous=json.load(stream)
        assert previous['base_state_count']==base_count and previous['hit'] is None
        assert Path(previous['source']).resolve()==args.source.resolve()
        states.extend(previous['new_state'])
    seen=[{},{}]
    for index,row in enumerate(states):
        seen[row['side']][canonical(decode(row['edges']))]=index
    print(json.dumps({'loaded':base_count,'seconds':time.monotonic()-started}),flush=True)
    queue=deque(previous['queue'] if previous else [])
    hit=None
    counts=Counter(previous['move_count'] if previous else {})
    conflicts=previous['factor_conflict_count'] if previous else 0

    def insert(graph, value, parent, move):
        nonlocal hit,conflicts
        side=states[parent]['side']
        key=canonical(graph)
        if key in seen[side]:
            conflicts += value!=factor(states[seen[side][key]])
            return
        index=len(states)
        row={'edges':encode(graph),'factor':value,'parent':parent,'move':move,'side':side}
        states.append(row)
        seen[side][key]=index
        queue.append(index)
        if key in seen[1-side]:
            other=seen[1-side][key]
            if value==factor(states[other]):
                hit=(index,other) if side==0 else (other,index)

    base_cursor=previous['base_scanned'] if previous else 0
    processed_new=previous['new_processed'] if previous else 0
    stopped=None
    while hit is None and (base_cursor<base_count or queue):
        if len(states)-base_count>=args.limit or time.monotonic()-started>=args.seconds:
            stopped='new_state_or_time_limit'
            break
        if base_cursor<base_count:
            index=base_cursor
            base_cursor+=1
            moves=reflections(decode(states[index]['edges']),half)
        else:
            index=queue.popleft()
            graph=decode(states[index]['edges'])
            moves=list(reflections(graph,half))
            moves.extend((updated,(),(),{'kind':'twist',**move}) for updated,move in compensated_twists(graph))
            if len(graph)>4:
                for center in graph:
                    result=remove_star(graph,center)
                    if result is not None:
                        updated,alpha,beta,move=result
                        moves.append((updated,beta,alpha,move))
            processed_new+=1
        value=factor(states[index])
        for graph,numerator,denominator,move in moves:
            counts[move['kind']]+=1
            insert(graph,change_factor(value,numerator,denominator),index,move)
            if hit is not None: break
        if (base_cursor+processed_new)%1000==0:
            print(json.dumps({'base_cursor':base_cursor,'new_state':len(states)-base_count,'new_processed':processed_new,
                              'seconds':time.monotonic()-started}),flush=True)
    chains=[]
    for index in hit or []:
        chain=[]
        while index is not None:
            row=states[index]
            chain.append({key:row[key] for key in ('edges','factor','move')})
            index=row['parent']
        chains.append(list(reversed(chain)))
    result={'purpose':'Exact reflection extension of a saved homogeneous weighted orbit; no Martin prefix',
            'source':str(args.source),'base_state_count':base_count,'base_scanned':base_cursor,
            'seed_maximum_vertices':baseline['maximum_vertices'],
            'original_duplication_factor':original_q,'half_degree_form':half,
            'resume_source':str(args.resume) if args.resume else None,
            'new_state_count':len(states)-base_count,'new_processed':processed_new,
            'queue':list(queue),'hit':hit,'stopped':stopped,'move_count':dict(counts),
            'factor_conflict_count':conflicts,'elapsed_seconds':time.monotonic()-started,
            'chain':chains,'meeting_mapping':isomorphism(decode(states[hit[0]]['edges']),decode(states[hit[1]]['edges'])) if hit else None,
            'new_state':states[base_count:]}
    suffix=f'-{args.limit}' if args.resume else ''
    stem='star-reflection-closure' if original_q is None else f'star-reflection-rational-q{original_q}-max{baseline["maximum_vertices"]}'
    with gzip.open(WORK/f'{stem}{suffix}.json.gz','wt') as stream:
        json.dump(result,stream,separators=(',',':'))
    print(json.dumps({key:value for key,value in result.items() if key not in {'new_state','chain','queue'}}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path,default=WORK/'star-triangle-bridge-0-12-100000.json.gz')
    parser.add_argument('--limit',type=int,default=10000)
    parser.add_argument('--seconds',type=int,default=180)
    parser.add_argument('--resume',type=Path)
    main(parser.parse_args())
