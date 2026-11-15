"""Star/triangle search on an open parameter-ordering cone.

Coordinates are x=a-b, y=b-c, z=c. This is an exact cone-wide identity
search with factorial potentials, not a specialization or Martin prefix.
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


def ordered(graph,order=(0,1,2)):
    result=graph.copy()
    for u,v in result.edges:
        value=result[u][v]['weight']
        a,b,c=(value[index] for index in order)
        result[u][v]['weight']=(a,a+b,a+b+c)
    return result


def search(args):
    star_triangle_orbit.HALF=HALF
    star_triangle_orbit.FULL=FULL
    graphs=load_graphs()
    order=tuple(map(int,args.order))
    initial=ordered(first_reduction(graphs[31],3),order)
    target=ordered(first_reduction(graphs[35],1),order)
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
        assert all(degree(graph,u)==FULL for u in graph)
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
    result={'purpose':('Exact ordered-cone partial-triangle certificate search' if args.partial else 'Exact ordered-cone whole-triangle certificate search'),
            'identity':[31,3,35,1],'original_coordinate':['a','b','c'],
            'coordinate':[labels[0]+'-'+labels[1],labels[1]+'-'+labels[2],labels[2]],
            'parameter_domain':'>'.join(labels)+'>0','parameter_order':order,
            'coefficient_transform':'reorder coefficients by parameter_order, then take prefix sums',
            'half_degree_form':HALF,'degree_form':FULL,'maximum_vertices':args.max_vertices,'minimum_vertices':4,
            'partial_triangle':args.partial,
            'state_limit':args.limit,'time_limit':args.seconds,'state_count':len(states),'processed':processed,
            'queue':list(queue),'exhausted':not queue and hit is None,'stopped':stopped,'hit':hit,
            'hit_factor_is_one':hit is not None and not states[hit]['factor'],
            'factor_conflict':conflicts,'move_count':dict(counts),'elapsed_seconds':time.monotonic()-started,
            'chain':list(reversed(chain)),
            'target_mapping':isomorphism(states[hit]['graph'],target) if hit is not None else None,
            'state':[{'edges':encode(row['graph']),**{key:value for key,value in row.items() if key!='graph'}} for row in states]}
    suffix=('-'+args.order if args.order!='012' else '')+('-partial' if args.partial else '')
    with gzip.open(WORK/f'ordered-cone-star-{args.max_vertices}{suffix}.json.gz','wt') as stream:
        json.dump(result,stream,separators=(',',':'))
    print(json.dumps({key:value for key,value in result.items() if key not in {'state','chain','queue','factor_conflict'}}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-vertices',type=int,default=11)
    parser.add_argument('--limit',type=int,default=5000)
    parser.add_argument('--seconds',type=int,default=120)
    parser.add_argument('--order',choices=['012','021','102','120','201','210'],default='012')
    parser.add_argument('--partial',action='store_true')
    search(parser.parse_args())
