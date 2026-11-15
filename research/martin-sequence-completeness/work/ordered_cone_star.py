"""Star/triangle search on an open parameter-ordering cone.

The default coordinates are x=a-b, y=b-c, z=c; dominant and triangle-inequality
cones are also supported. This is an exact cone-wide identity search with
factorial potentials, not a specialization or Martin prefix.
"""

import argparse
from collections import Counter,deque
import gzip
import json
from pathlib import Path
import time

import star_triangle_orbit
from star_triangle_orbit import canonical,change_factor,insertions,remove_star
from exceptional_pair import first_reduction,load_graphs
from weighted_symmetry import compensated_twists,degree,encode,isomorphism


WORK=Path(__file__).resolve().parent
HALF=(2,4,6)
FULL=(4,8,12)


def transformed_value(value,order,cone):
    a,b,c=(value[index] for index in order)
    if cone=='ordered':return (a,a+b,a+b+c)
    if cone=='dominant':return (a,a+b,a+c)
    assert cone=='triangle'
    return (b+c,a+c,a+b)


def ordered(graph,order=(0,1,2),cone='ordered'):
    result=graph.copy()
    for u,v in result.edges:
        result[u][v]['weight']=transformed_value(result[u][v]['weight'],order,cone)
    return result


def search(args):
    graphs=load_graphs()
    order=tuple(map(int,args.order))
    r_form=transformed_value((1,1,1),order,args.cone)
    half=tuple(2*x for x in r_form)
    full=tuple(4*x for x in r_form)
    star_triangle_orbit.HALF=half
    star_triangle_orbit.FULL=full
    initial=ordered(first_reduction(graphs[31],3),order,args.cone)
    target=ordered(first_reduction(graphs[35],1),order,args.cone)
    target_key=canonical(target)
    states=[{'graph':initial,'factor':(),'parent':None,'move':None}]
    seen={canonical(initial):0}
    queue=deque([0])
    started=time.monotonic()
    counts=Counter()
    conflicts=[]
    hit=None
    stopped=None

    def insert(graph,factor,parent,move):
        nonlocal hit
        assert all(degree(graph,u)==full for u in graph)
        assert all(min(data['weight'])>=0 and any(data['weight']) for u,v,data in graph.edges(data=True))
        key=canonical(graph)
        if key in seen:
            old=seen[key]
            if factor!=states[old]['factor']:
                conflicts.append({'old':old,'parent':parent,'move':move,'factor':factor,'old_factor':states[old]['factor']})
            return
        index=len(states)
        states.append({'graph':graph,'factor':factor,'parent':parent,'move':move})
        seen[key]=index
        queue.append(index)
        if key==target_key:hit=index

    processed=0
    while queue and hit is None:
        if len(states)>=args.limit or time.monotonic()-started>=args.seconds:
            stopped='state_or_time_limit'
            break
        index=queue.popleft()
        row=states[index]
        graph=row['graph']
        for updated,move in compensated_twists(graph):
            counts['twist']+=1
            insert(updated,row['factor'],index,{'kind':'twist',**move})
        if len(graph)<args.max_vertices:
            for updated,alpha,beta,move in insertions(graph,args.partial):
                assert all(any(form) for form in (*alpha,*beta))
                counts['triangle_to_star']+=1
                insert(updated,change_factor(row['factor'],alpha,beta),index,move)
        if len(graph)>4:
            for center in graph:
                result=remove_star(graph,center)
                if result is None:continue
                updated,alpha,beta,move=result
                if not all(any(form) for form in (*alpha,*beta)):continue
                counts['star_to_triangle']+=1
                insert(updated,change_factor(row['factor'],beta,alpha),index,move)
        processed+=1
        if processed%100==0:
            print(json.dumps({'processed':processed,'states':len(states),'queue':len(queue),'seconds':time.monotonic()-started}),flush=True)
    chain=[]
    cursor=hit
    while cursor is not None:
        row=states[cursor]
        chain.append({'edges':encode(row['graph']),'factor':row['factor'],'move':row['move']})
        cursor=row['parent']
    labels=['abc'[index] for index in order]
    if args.cone=='ordered':
        coordinate=[labels[0]+'-'+labels[1],labels[1]+'-'+labels[2],labels[2]]
        domain='>'.join(labels)+'>0'
        transform='reorder coefficients by parameter_order, then (A,A+B,A+B+C)'
    elif args.cone=='dominant':
        coordinate=[labels[0]+'-'+labels[1]+'-'+labels[2],labels[1],labels[2]]
        domain=labels[0]+'>'+labels[1]+'+'+labels[2]+'; '+labels[1]+','+labels[2]+'>0'
        transform='reorder coefficients by parameter_order, then (A,A+B,A+C)'
    else:
        coordinate=['('+labels[j]+'+'+labels[k]+'-'+labels[i]+')/2' for i,j,k in ((0,1,2),(1,0,2),(2,0,1))]
        domain='a,b,c>0; a<b+c; b<a+c; c<a+b'
        transform='reorder coefficients by parameter_order, then (B+C,A+C,A+B)'
    result={'purpose':f'Exact {args.cone}-cone '+('partial-triangle' if args.partial else 'whole-triangle')+' certificate search',
            'identity':[31,3,35,1],'original_coordinate':['a','b','c'],
            'coordinate':coordinate,'parameter_domain':domain,'parameter_order':order,'cone':args.cone,
            'coefficient_transform':transform,
            'half_degree_form':half,'degree_form':full,'maximum_vertices':args.max_vertices,'minimum_vertices':4,
            'partial_triangle':args.partial,
            'state_limit':args.limit,'time_limit':args.seconds,'state_count':len(states),'processed':processed,
            'queue':list(queue),'exhausted':not queue and hit is None,'stopped':stopped,'hit':hit,
            'hit_factor_is_one':hit is not None and not states[hit]['factor'],
            'factor_conflict':conflicts,'move_count':dict(counts),'elapsed_seconds':time.monotonic()-started,
            'chain':list(reversed(chain)),
            'target_mapping':isomorphism(states[hit]['graph'],target) if hit is not None else None,
            'state':[{'edges':encode(row['graph']),**{key:value for key,value in row.items() if key!='graph'}} for row in states]}
    suffix=('-'+args.order if args.order!='012' else '')+('-partial' if args.partial else '')
    with gzip.open(WORK/f'{args.cone}-cone-star-{args.max_vertices}{suffix}.json.gz','wt') as stream:
        json.dump(result,stream,separators=(',',':'))
    print(json.dumps({key:value for key,value in result.items() if key not in {'state','chain','queue','factor_conflict'}}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-vertices',type=int,default=11)
    parser.add_argument('--limit',type=int,default=5000)
    parser.add_argument('--seconds',type=int,default=120)
    parser.add_argument('--order',choices=['012','021','102','120','201','210'],default='012')
    parser.add_argument('--partial',action='store_true')
    parser.add_argument('--cone',choices=['ordered','dominant','triangle'],default='ordered')
    search(parser.parse_args())
