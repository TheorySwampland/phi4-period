"""Period certificate search with signed edge exponents and positive local stars.

No Martin invariant is assigned to a signed intermediate graph. The potential
records products of Gamma(linear form), not factorials.
"""

import argparse
from collections import Counter,deque
import gzip
from itertools import combinations
import json
from pathlib import Path
import time

import networkx as nx
import pynauty
import star_triangle_orbit as star
import weighted_symmetry as symmetry
from exceptional_pair import first_reduction,load_graphs


WORK=Path(__file__).resolve().parent
SOURCE=WORK/'star-triangle-orbit-0-11.json.gz'
HALF=(2,2,2)
FULL=(4,4,4)


def decode(edges):
    graph=nx.Graph()
    for u,v,value in edges:graph.add_edge(u,v,weight=tuple(value))
    return graph


def canonical(graph):
    """Vertex and edge color classes stay disjoint even for negative weights."""
    nodes=sorted(graph)
    position={u:i for i,u in enumerate(nodes)}
    adjacency={i:[] for i in range(len(nodes))}
    colors={('vertex',()):set(range(len(nodes)))}
    for index,(u,v,data) in enumerate(graph.edges(data=True),len(nodes)):
        a,b=position[u],position[v]
        adjacency[index]=[a,b]
        adjacency[a].append(index);adjacency[b].append(index)
        colors.setdefault(('edge',data['weight']),set()).add(index)
    item=pynauty.Graph(number_of_vertices=len(adjacency),adjacency_dict=adjacency,
                       vertex_coloring=[colors[color] for color in sorted(colors)])
    return tuple((color,len(colors[color])) for color in sorted(colors)),pynauty.certificate(item)


def strictly_positive(form):
    return all(value>=0 for value in form) and any(form)


def insertions(graph,mode):
    for triangle in combinations(sorted(graph),3):
        edges=list(combinations(triangle,2))
        available=[symmetry.edge_weight(graph,*edge) for edge in edges]
        choices=[]
        if mode=='whole':
            if tuple(map(sum,zip(*available)))==HALF:choices=[available]
        else:
            for missing in range(3):
                chosen=[value for value in available]
                selected=[chosen[j] for j in range(3) if j!=missing]
                if not all(strictly_positive(value) for value in selected):continue
                chosen[missing]=symmetry.sub(HALF,symmetry.add(*selected))
                if chosen not in choices:choices.append(chosen)
        for beta in choices:
            alpha=[symmetry.sub(HALF,beta[j]) for j in (2,1,0)]
            if not all(strictly_positive(value) for value in (*alpha,*beta)):continue
            updated=graph.copy()
            for (u,v),old,removed in zip(edges,available,beta):
                residual=symmetry.sub(old,removed)
                if any(residual):updated.add_edge(u,v,weight=residual)
                elif updated.has_edge(u,v):updated.remove_edge(u,v)
            center=next(i for i in range(1,len(graph)+2) if i not in graph)
            for u,value in zip(triangle,alpha):updated.add_edge(center,u,weight=value)
            yield updated,beta,alpha,{'kind':'triangle_to_star','triangle':triangle,'center':center,
                'triangle_weight':beta,'star_weight':alpha,'insertion_mode':mode}


def contraction(graph,center):
    neighbors=sorted(graph[center])
    if len(neighbors)!=3:return None
    alpha=[symmetry.edge_weight(graph,center,u) for u in neighbors]
    beta=[symmetry.sub(HALF,alpha[j]) for j in (2,1,0)]
    if not all(strictly_positive(value) for value in (*alpha,*beta)):return None
    updated=graph.copy();updated.remove_node(center)
    for (u,v),value in zip(combinations(neighbors,2),beta):
        combined=symmetry.add(symmetry.edge_weight(updated,u,v),value)
        if any(combined):updated.add_edge(u,v,weight=combined)
        elif updated.has_edge(u,v):updated.remove_edge(u,v)
    # Cancellation against a negative residual edge must remove the edge. The
    # older nonnegative-graph helper did not need this cancellation branch.
    return updated,alpha,beta,{'kind':'star_to_triangle','center':center,
        'triangle':neighbors,'star_weight':alpha,'triangle_weight':beta}


def main(args):
    with gzip.open(SOURCE,'rt') as stream:seed=json.load(stream)
    if args.initial_only:seed['state']=seed['state'][:1]
    states=[]
    for old in seed['state']:
        states.append({'graph':decode(old['edges']),'gamma':tuple((tuple(form),-count) for form,count in old['factor']),
                       'parent':old['parent'],'move':old['move']})
    assert all(len(row['graph'])<=args.max_vertices for row in states), 'seed exceeds the requested vertex bound'
    seen={canonical(row['graph']):i for i,row in enumerate(states)}
    queue=deque(range(len(states)))
    target=first_reduction(load_graphs()[35],1)
    target_key=canonical(target)
    symmetry.nonnegative=lambda value:True
    star.nonnegative=lambda value:all(x>=0 for x in value)
    star.HALF=HALF
    star.FULL=FULL
    started=time.monotonic()
    counts=Counter()
    conflicts=[]
    hit=None
    stop=None

    def insert(graph,potential,parent,move):
        nonlocal hit
        assert all(symmetry.degree(graph,u)==FULL for u in graph)
        assert all(any(data['weight']) for u,v,data in graph.edges(data=True))
        key=canonical(graph)
        if key in seen:
            old=seen[key]
            if potential!=states[old]['gamma']:
                conflicts.append({'old':old,'parent':parent,'move':move,'gamma':potential,'old_gamma':states[old]['gamma']})
            return
        index=len(states)
        states.append({'graph':graph,'gamma':potential,'parent':parent,'move':move})
        seen[key]=index;queue.append(index)
        if key==target_key:hit=index

    processed=0
    while queue and hit is None:
        if len(states)>=args.limit or time.monotonic()-started>=args.seconds:
            stop='state_or_time_limit';break
        index=queue.popleft()
        row=states[index];graph=row['graph']
        for updated,move in symmetry.compensated_twists(graph):
            counts['signed_twist']+=1
            insert(updated,row['gamma'],index,{'kind':'twist',**move})
        if len(graph)<args.max_vertices:
            for updated,numerator,denominator,move in insertions(graph,args.insertion):
                counts['triangle_to_star']+=1
                insert(updated,star.change_factor(row['gamma'],numerator,denominator),index,move)
        if len(graph)>4:
            for center in graph:
                result=contraction(graph,center)
                if result is None:continue
                updated,alpha,beta,move=result
                if not all(strictly_positive(value) for value in (*alpha,*beta)):continue
                counts['star_to_triangle']+=1
                insert(updated,star.change_factor(row['gamma'],alpha,beta),index,move)
        processed+=1
        if processed%100==0:
            print(json.dumps({'processed':processed,'states':len(states),'queue':len(queue),'seconds':time.monotonic()-started}),flush=True)
    chain=[];cursor=hit
    while cursor is not None:
        row=states[cursor]
        chain.append({'edges':symmetry.encode(row['graph']),'gamma_potential':row['gamma'],'move':row['move']})
        cursor=row['parent']
    result={'purpose':'Signed-exponent PERIOD certificate search; no Martin value on signed states',
            'identity':[31,3,35,1],'source_seed':SOURCE.name,'seed_state_count':len(seed['state']),
            'initial_only':args.initial_only,
            'parameter_domain':'a,b,c>0','degree_form':FULL,'half_degree_form':HALF,
            'insertion_mode':args.insertion,'maximum_vertices':args.max_vertices,'minimum_vertices':4,
            'state_limit':args.limit,'time_limit':args.seconds,'state_count':len(states),'processed':processed,
            'queue':list(queue),'exhausted':not queue and hit is None,'stopped':stop,'hit':hit,
            'hit_gamma_factor_is_one':hit is not None and not states[hit]['gamma'],
            'gamma_conflict':conflicts,'move_count':dict(counts),'elapsed_seconds':time.monotonic()-started,
            'chain':list(reversed(chain)),
            'target_mapping':symmetry.isomorphism(states[hit]['graph'],target) if hit is not None else None,
            'state':[{'edges':symmetry.encode(row['graph']),'gamma_potential':row['gamma'],
                      'parent':row['parent'],'move':row['move']} for row in states]}
    with gzip.open(WORK/f'signed-star-period-{args.insertion}-{args.max_vertices}.json.gz','wt') as stream:
        json.dump(result,stream,separators=(',',':'))
    print(json.dumps({key:value for key,value in result.items() if key not in {'state','chain','queue','gamma_conflict'}}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-vertices',type=int,default=11)
    parser.add_argument('--limit',type=int,default=10000)
    parser.add_argument('--seconds',type=int,default=120)
    parser.add_argument('--insertion',choices=['whole','two_saturated'],default='whole')
    parser.add_argument('--initial-only',action='store_true')
    main(parser.parse_args())
