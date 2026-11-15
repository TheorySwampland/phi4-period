"""Targeted second-star interaction across a blocked numerator spoke.

The seed class has 38 insertions across the 116 four-stars blocked by -a.
A first interaction twist must contain the blocked center and the new star.
Subsequent search prioritizes contractions; at eleven vertices it allows only
contractions and safe reflections, while lower states also allow signed twists.
"""

import argparse
from collections import Counter
import gzip
from hashlib import sha256
import heapq
from itertools import combinations
import json
from pathlib import Path
import time

import networkx as nx

from barnes_target import match_target
from chamber_reflection_probe import cut_readback
from exceptional_pair import first_reduction,load_graphs
from signed_reflection_closure import reflections
from signed_star_period import canonical,decode,contraction,strictly_positive,HALF,FULL
from star_triangle_orbit import change_factor
import weighted_symmetry as symmetry


WORK=Path(__file__).resolve().parent
SOURCE=WORK/'signed-star-period-two_saturated-10.json.gz'
SIGN=WORK/'chamber-reflection-sign.json.gz'


def gamma(row):return tuple((tuple(form),count) for form,count in row['gamma_potential'])


def targeted_insert(graph,blocked,other,middle):
    selected={tuple(sorted((blocked,middle))):symmetry.edge_weight(graph,blocked,middle),
              tuple(sorted((other,middle))):symmetry.edge_weight(graph,other,middle)}
    if not all(strictly_positive(value) for value in selected.values()):return None
    missing=symmetry.sub(HALF,symmetry.add(*selected.values()))
    if not strictly_positive(missing):return None
    selected[tuple(sorted((blocked,other)))]=missing
    triangle=sorted((blocked,other,middle))
    edges=list(combinations(triangle,2))
    beta=[selected[edge] for edge in edges]
    alpha=[symmetry.sub(HALF,beta[j]) for j in (2,1,0)]
    assert all(strictly_positive(value) for value in (*alpha,*beta))
    updated=graph.copy()
    for (u,v),weight in zip(edges,beta):
        residual=symmetry.sub(symmetry.edge_weight(updated,u,v),weight)
        if any(residual):updated.add_edge(u,v,weight=residual)
        elif updated.has_edge(u,v):updated.remove_edge(u,v)
    center=next(i for i in range(1,len(graph)+2) if i not in graph)
    for u,weight in zip(triangle,alpha):updated.add_edge(center,u,weight=weight)
    assert all(symmetry.degree(updated,u)==FULL for u in updated)
    return updated,beta,alpha,{'kind':'triangle_to_star','triangle':triangle,'center':center,
        'triangle_weight':beta,'star_weight':alpha,'insertion_mode':'two_saturated_across_negative_a'}


def marked_twists(graph,marked,audit):
    """Filter boundary sets before deduplicating their labeled graph outputs."""
    nodes=sorted(graph)
    seen=set()
    for boundary in combinations(nodes,4):
        if not marked.issubset(boundary):continue
        boundary_set=set(boundary)
        components=sorted(tuple(sorted(part)) for part in nx.connected_components(graph.subgraph(set(nodes)-boundary_set)))
        if len(components)<2:continue
        audit['separator']+=1
        for mask in range(1,(1<<len(components))-1):
            if not mask&1:continue
            side={u for i,part in enumerate(components) if mask>>i&1 for u in part}
            for order in (boundary,(boundary[0],boundary[2],boundary[1],boundary[3]),
                          (boundary[0],boundary[3],boundary[1],boundary[2])):
                a,b,c,d=order
                sigma={a:b,b:a,c:d,d:c}
                degree_side=[]
                for u in order:
                    value=(0,0,0)
                    for v in side:value=symmetry.add(value,symmetry.edge_weight(graph,u,v))
                    degree_side.append(value)
                t=symmetry.half(symmetry.add(symmetry.sub(degree_side[0],degree_side[1]),
                                            symmetry.sub(degree_side[2],degree_side[3])))
                w=symmetry.half(symmetry.sub(symmetry.sub(degree_side[0],degree_side[1]),
                                            symmetry.sub(degree_side[2],degree_side[3])))
                updated=nx.Graph();updated.add_nodes_from(nodes)
                for u,v,data in graph.edges(data=True):
                    if u in side and v in boundary_set:v=sigma[v]
                    elif v in side and u in boundary_set:u=sigma[u]
                    updated.add_edge(u,v,weight=data['weight'])
                for u,v,change in ((a,c,t),(b,d,symmetry.neg(t)),(a,d,w),(b,c,symmetry.neg(w))):
                    value=symmetry.add(symmetry.edge_weight(updated,u,v),change)
                    if any(value):updated.add_edge(u,v,weight=value)
                    elif updated.has_edge(u,v):updated.remove_edge(u,v)
                audit['formal_twist']+=1
                key=tuple(sorted((min(u,v),max(u,v),data['weight']) for u,v,data in updated.edges(data=True)))
                if key in seen:continue
                seen.add(key)
                yield updated,{'boundary_order':order,'interior_side':sorted(side),
                               'shift_ac_minus_bd':t,'shift_ad_minus_bc':w}


def main(args):
    started=time.monotonic()
    source_raw=SOURCE.read_bytes()
    source=json.loads(gzip.decompress(source_raw))
    with gzip.open(SIGN,'rt') as stream:sign=json.load(stream)
    states=[{'graph':decode(row['edges']),'gamma_potential':gamma(row),
             'parent':row['parent'],'move':row['move']} for row in source['state']]
    base_count=len(states)
    seen={canonical(row['graph']):index for index,row in enumerate(states)}
    heap=[]
    counts=Counter()
    conflicts=[]
    reduced=[]
    processed=0
    hit=None;hit_match=None;stopped=None
    target=first_reduction(load_graphs()[35],1)
    target_key=canonical(target)
    symmetry.nonnegative=lambda value:True

    def insert(graph,potential,parent,move):
        nonlocal hit,hit_match
        assert all(symmetry.degree(graph,u)==FULL for u in graph)
        key=canonical(graph)
        if key in seen:
            index=seen[key]
            if potential!=states[index]['gamma_potential']:
                conflicts.append({'old':index,'parent':parent,'move':move,
                                  'gamma':potential,'old_gamma':states[index]['gamma_potential']})
            return index
        index=len(states)
        states.append({'graph':graph,'gamma_potential':potential,'parent':parent,'move':move})
        seen[key]=index
        contractible=sum(len(graph[u])==3 for u in graph)
        heapq.heappush(heap,(len(graph),-contractible,index))
        if len(graph)<=9:
            reduced.append(index)
            print(json.dumps({'event':'new_reduced_core','index':index,'vertices':len(graph),
                              'edges':graph.number_of_edges(),'gamma':potential}),flush=True)
            if key==target_key and not potential:
                hit=index;hit_match={'kind':'fixed_target','vertex_mapping':symmetry.isomorphism(graph,target)}
            else:
                for candidate in match_target(graph,potential,target):
                    if all(strictly_positive(form) for form in candidate['parameter_form']):
                        hit=index;hit_match={'kind':'barnes_target',**candidate};break
        return index

    blocked=sorted({(row['seed_state'],row['center'],row['globally_negative_spoke']['neighbor']) for row in sign['witness']})
    seeds=[]
    for index,center,other in blocked:
        graph=states[index]['graph']
        for middle in sorted(set(graph[center])&set(graph[other])):
            result=targeted_insert(graph,center,other,middle)
            if result is not None:
                seeds.append((index,center,other,middle,result))
    assert len(seeds)==38
    seed_record=[]
    seed_done=0
    for base,blocked_center,other,middle,result in seeds:
        if len(states)-base_count>=args.limit or time.monotonic()-started>=args.seconds:
            stopped='limit_during_seed_generation';break
        graph,beta,alpha,move=result
        potential=change_factor(states[base]['gamma_potential'],beta,alpha)
        raw_index=insert(graph,potential,base,move)
        representative=states[raw_index]['graph']
        mapping=symmetry.isomorphism(graph,representative)
        assert mapping is not None
        marked={mapping[blocked_center],mapping[move['center']]}
        count=0
        audit=Counter()
        for updated,twist in marked_twists(representative,marked,audit):
            count+=1;counts['first_two_center_twist']+=1
            insert(updated,states[raw_index]['gamma_potential'],raw_index,{'kind':'twist',**twist})
        counts['marked_separator']+=audit['separator']
        counts['formal_marked_twist']+=audit['formal_twist']
        counts['targeted_insertion']+=1
        seed_record.append({'base_state':base,'blocked_center':blocked_center,'negative_neighbor':other,
                            'middle':middle,'inserted_state':raw_index,'representative_mapping':mapping,
                            'marked_center_pair':sorted(marked),'interaction_twist_count':count,
                            'marked_separator_count':audit['separator'],'formal_marked_twist_count':audit['formal_twist']})
        seed_done+=1
    print(json.dumps({'seed_insertions':seed_done,'interaction_twists':counts['first_two_center_twist'],
                      'new_states':len(states)-base_count,'seconds':time.monotonic()-started}),flush=True)
    while heap and hit is None and stopped is None:
        if len(states)-base_count>=args.limit or time.monotonic()-started>=args.seconds:
            stopped='new_state_or_time_limit';break
        _,_,index=heapq.heappop(heap)
        row=states[index];graph=row['graph']
        if len(graph)>4:
            for center in graph:
                result=contraction(graph,center)
                if result is None:continue
                updated,alpha,beta,move=result
                counts['star_contraction']+=1
                insert(updated,change_factor(row['gamma_potential'],alpha,beta),index,move)
        for updated,numerator,denominator,move in reflections(graph):
            counts['safe_four_star_reflection']+=1
            insert(updated,change_factor(row['gamma_potential'],numerator,denominator),index,move)
        if len(graph)<=10:
            for updated,move in symmetry.compensated_twists(graph):
                counts['lower_vertex_signed_twist']+=1
                insert(updated,row['gamma_potential'],index,{'kind':'twist',**move})
        processed+=1
        if processed%500==0:
            print(json.dumps({'processed_new':processed,'new_states':len(states)-base_count,
                              'new_reduced_cores':len(reduced),'queue':len(heap),
                              'seconds':time.monotonic()-started}),flush=True)
    chain=[];cursor=hit
    while cursor is not None:
        row=states[cursor]
        chain.append({'edges':symmetry.encode(row['graph']),'gamma_potential':row['gamma_potential'],'move':row['move']})
        cursor=row['parent']
    chain.reverse()
    witness={'witness':['1/3','1/3','1/3']}
    readback=cut_readback(chain,witness) if hit is not None else None
    result={'purpose':'Targeted two-star interaction across the negative-a spoke; period certificates only',
            'boundary_filter_order':'Marked boundary sets are selected before labeled-output deduplication',
            'superseded_record':'two-star-targeted-superseded.json.gz',
            'source':SOURCE.name,'source_sha256':sha256(source_raw).hexdigest(),'base_state_count':base_count,
            'targeted_seed_count':len(seeds),'targeted_seed_processed':seed_done,'seed':seed_record,
            'selection':'Two positive path bundles saturated across a blocked -a edge; first new twist contains blocked and inserted centers',
            'closure':'Contractions prioritized; safe reflections at every new state; signed twists only at <=10 vertices; no further insertions',
            'new_state_count':len(states)-base_count,'processed_new':processed,'queue':heap,
            'new_reduced_state_index':reduced,'hit':hit,'hit_match':hit_match,'cut_readback':readback,
            'stopped':stopped,'new_state_limit':args.limit,'time_limit':args.seconds,
            'move_count':dict(counts),'gamma_conflict':conflicts,'elapsed_seconds':time.monotonic()-started,
            'chain':chain,'new_state':[{'edges':symmetry.encode(row['graph']),'gamma_potential':row['gamma_potential'],
                                      'parent':row['parent'],'move':row['move']} for row in states[base_count:]]}
    with gzip.open(WORK/'two-star-targeted.json.gz','wt') as stream:json.dump(result,stream,separators=(',',':'))
    metadata={key:value for key,value in result.items() if key not in {'new_state','chain','seed','queue','gamma_conflict','cut_readback','new_reduced_state_index'}}
    metadata['new_reduced_count']=len(reduced)
    print(json.dumps(metadata),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--limit',type=int,default=10000)
    parser.add_argument('--seconds',type=int,default=150)
    main(parser.parse_args())
