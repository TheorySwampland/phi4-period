"""A focused chamber-only reflection/contraction probe for the 31/35 pair.

Graph, exact Gamma potential, and exact rational positivity polygon all enter
the state key. No star insertion or ten-vertex twist expansion is performed.
"""

import argparse
from collections import Counter,deque
from fractions import Fraction
import gzip
from hashlib import sha256
import json
from pathlib import Path
import time

import signed_star_period as signed
import weighted_symmetry as symmetry
from barnes_target import match_target
from chamber_escape import positive_polygon
from exceptional_pair import first_reduction,load_graphs
from star_triangle_orbit import change_factor


WORK=Path(__file__).resolve().parent
SOURCE=WORK/'signed-star-period-two_saturated-10.json.gz'
HALF=(2,2,2)
FULL=(4,4,4)
UNIT=((1,0,0),(0,1,0),(0,0,1))


def gamma(row):
    return tuple((tuple(form),count) for form,count in row['gamma_potential'])


def full_positive(form):
    return min(form)>=0 and any(form)


def polygon_key(domain):
    """Remove collinear points to give the closed rational polygon a stable key."""
    points=sorted(set(tuple(map(Fraction,point)) for point in domain['polygon']))
    def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    lower=[]
    for point in points:
        while len(lower)>=2 and cross(lower[-2],lower[-1],point)<=0:lower.pop()
        lower.append(point)
    upper=[]
    for point in reversed(points):
        while len(upper)>=2 and cross(upper[-2],upper[-1],point)<=0:upper.pop()
        upper.append(point)
    return tuple(sorted(lower[:-1]+upper[:-1]))


def chamber_reflections(graph,counts):
    for center in sorted(graph):
        adjacent=sorted(graph[center])
        if len(adjacent)!=4:continue
        for second in range(1,4):
            order=[adjacent[0],adjacent[second],*(u for u in adjacent[1:] if u!=adjacent[second])]
            a,b,c,d=order
            old=[symmetry.edge_weight(graph,center,u) for u in order]
            new=[symmetry.sub(HALF,old[j]) for j in (1,0,3,2)]
            delta=symmetry.sub(HALF,symmetry.add(old[0],old[1]))
            if not any(delta):continue
            if all(full_positive(form) for form in (*old,*new)):
                counts['previous_full_cone_reflection_skipped']+=1
                continue
            counts['mixed_reflection_candidate']+=1
            domain=positive_polygon([*UNIT,*old,*new])
            if domain is None:
                counts['mixed_reflection_infeasible']+=1
                continue
            counts['mixed_reflection_feasible']+=1
            updated=graph.copy()
            for u,value in zip(order,new):updated.add_edge(center,u,weight=value)
            for u,v,change in ((a,b,symmetry.neg(delta)),(c,d,delta)):
                value=symmetry.add(symmetry.edge_weight(updated,u,v),change)
                if any(value):updated.add_edge(u,v,weight=value)
                elif updated.has_edge(u,v):updated.remove_edge(u,v)
            yield updated,old,new,domain,{'kind':'chamber_four_star_reflection','center':center,
                'neighbor_order':order,'old_spoke':old,'new_spoke':new,'delta':delta,
                'gamma_convention':'Gamma(old spoke)/Gamma(new spoke)'}


def cut_readback(chain,domain):
    witness=tuple(map(Fraction,domain['witness']))
    result=[]
    for index,row in enumerate(chain):
        graph=signed.decode(row['edges']);nodes=sorted(graph);anchor=nodes[0]
        minimum=None;checked=0
        for mask in range(1<<len(nodes)):
            if not mask&1 or not 2<=mask.bit_count()<=len(nodes)-2:continue
            side={u for i,u in enumerate(nodes) if mask>>i&1}
            value=sum(sum(coefficient*parameter for coefficient,parameter in zip(data['weight'],witness))
                      for u,v,data in graph.edges(data=True) if (u in side)!=(v in side))-4
            assert value>0,(index,side,value)
            minimum=value if minimum is None else min(minimum,value)
            checked+=1
        result.append({'state':index,'cut_count':checked,'minimum_strict_cut_margin':str(minimum)})
    return result


def main(args):
    started=time.monotonic()
    source_bytes=SOURCE.read_bytes();source=json.loads(gzip.decompress(source_bytes))
    states=source['state'];base_count=len(states)
    full_domain=positive_polygon(UNIT)
    for row in states:row['domain']=full_domain
    target=first_reduction(load_graphs()[35],1)
    target_key=signed.canonical(target)
    symmetry.nonnegative=lambda value:True
    # Keep the signed helper's exact cancellation logic; positivity is now
    # decided by the common rational chamber instead of coefficient signs.
    signed.strictly_positive=lambda form:any(form)
    seen={}
    graph_keys=set()
    queue=deque()
    counts=Counter()
    base_cursor=0;processed_new=0
    hit=None;hit_match=None;hit_domain=None;stopped=None

    def insert(graph,potential,domain,parent,move):
        nonlocal hit,hit_match,hit_domain
        assert all(symmetry.degree(graph,u)==FULL for u in graph)
        graph_key=signed.canonical(graph)
        key=(graph_key,potential,polygon_key(domain))
        if key in seen:return
        index=len(states)
        row={'edges':symmetry.encode(graph),'gamma_potential':potential,'domain':domain,
             'parent':parent,'move':move}
        states.append(row);seen[key]=index;graph_keys.add(graph_key);queue.append(index)
        if len(graph)!=9:return
        counts['nine_vertex_target_check']+=1
        if graph_key==target_key:
            counts['fixed_graph_match']+=1
            if not potential:
                hit=index;hit_domain=domain;hit_match={'kind':'fixed_target','vertex_mapping':symmetry.isomorphism(graph,target)}
                return
        for candidate in match_target(graph,potential,target):
            counts['barnes_graph_match']+=1
            common=positive_polygon([*domain['strict_constraint'],*candidate['parameter_form']])
            if common is not None:
                hit=index;hit_domain=common;hit_match={'kind':'barnes_target',**candidate}
                return
            counts['barnes_parameter_domain_rejected']+=1

    while hit is None and (base_cursor<base_count or queue):
        if len(states)-base_count>=args.limit or time.monotonic()-started>=args.seconds:
            stopped='new_state_or_time_limit';break
        if base_cursor<base_count:
            index=base_cursor;base_cursor+=1
            graph=signed.decode(states[index]['edges'])
            for updated,old,new,domain,move in chamber_reflections(graph,counts):
                insert(updated,change_factor(gamma(states[index]),old,new),domain,index,move)
                if hit is not None:break
        else:
            index=queue.popleft();processed_new+=1
            row=states[index];graph=signed.decode(row['edges'])
            if len(graph)==10:
                for center in graph:
                    result=signed.contraction(graph,center)
                    if result is None:continue
                    updated,alpha,beta,move=result
                    counts['formal_contraction']+=1
                    domain=positive_polygon([*row['domain']['strict_constraint'],*alpha,*beta])
                    if domain is None:
                        counts['contraction_domain_rejected']+=1
                        continue
                    counts['feasible_contraction']+=1
                    insert(updated,change_factor(gamma(row),alpha,beta),domain,index,move)
                    if hit is not None:break
            elif len(graph)==9:
                for updated,move in symmetry.compensated_twists(graph):
                    counts['signed_nine_vertex_twist']+=1
                    insert(updated,gamma(row),row['domain'],index,{'kind':'twist',**move})
                    if hit is not None:break
            else:raise AssertionError('The focused probe only retains nine or ten vertices')
        if (base_cursor+processed_new)%500==0:
            print(json.dumps({'seed_scanned':base_cursor,'new_states':len(states)-base_count,
                              'new_processed':processed_new,'seconds':time.monotonic()-started}),flush=True)
    chain=[];cursor=hit
    while cursor is not None:
        row=states[cursor]
        chain.append({key:row[key] for key in ('edges','gamma_potential','domain','move')})
        cursor=row['parent']
    chain.reverse()
    readback=cut_readback(chain,hit_domain) if hit is not None else None
    result={'purpose':'Chamber-only signed period reflection/contraction probe with Barnes target checks',
            'source':SOURCE.name,'source_sha256':sha256(source_bytes).hexdigest(),
            'seed_state_count':base_count,'seed_scanned':base_cursor,
            'new_state_count':len(states)-base_count,'new_weighted_graph_count':len(graph_keys),
            'new_processed':processed_new,'queue':list(queue),'state_key':'weighted graph + exact gamma potential + exact polygon',
            'new_state_limit':args.limit,'time_limit':args.seconds,'stopped':stopped,
            'move_count':dict(counts),'elapsed_seconds':time.monotonic()-started,
            'hit':hit,'hit_match':hit_match,'hit_domain':hit_domain,'cut_readback':readback,
            'chain':chain,'new_state':states[base_count:]}
    with gzip.open(WORK/'chamber-reflection-probe.json.gz','wt') as stream:
        json.dump(result,stream,separators=(',',':'))
    print(json.dumps({key:value for key,value in result.items() if key not in {'new_state','chain','queue','cut_readback'}}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--limit',type=int,default=20000)
    parser.add_argument('--seconds',type=int,default=180)
    main(parser.parse_args())
