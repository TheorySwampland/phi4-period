"""Fresh signed period search with a=-x,b=x+y,c=x+z and x,y,z>0."""

import argparse
from collections import Counter,deque
import gzip
import json
from pathlib import Path
import time

from exceptional_pair import first_reduction,load_graphs
from signed_reflection_closure import reflections
from signed_star_period import canonical,contraction,insertions,FULL
from star_triangle_orbit import change_factor
import weighted_symmetry as symmetry


WORK=Path(__file__).resolve().parent


def transform(graph):
    result=graph.copy()
    for u,v,data in result.edges(data=True):
        a,b,c=data['weight']
        data['weight']=(-a+b+c,b,c)
    return result


def main(args):
    graphs=load_graphs()
    initial=transform(first_reduction(graphs[31],3))
    target=transform(first_reduction(graphs[35],1))
    target_key=canonical(target)
    states=[{'graph':initial,'gamma':(),'parent':None,'move':None}]
    seen={canonical(initial):0}
    queue=deque([0])
    symmetry.nonnegative=lambda value:True
    started=time.monotonic()
    counts=Counter()
    conflicts=[]
    reduced=[0]
    processed=0
    stopped=None
    hit=None

    def insert(graph,potential,parent,move):
        nonlocal hit
        assert all(symmetry.degree(graph,u)==FULL for u in graph)
        key=canonical(graph)
        if key in seen:
            old=seen[key]
            if potential!=states[old]['gamma']:
                conflicts.append({'old':old,'parent':parent,'move':move,'gamma':potential,'old_gamma':states[old]['gamma']})
            return
        index=len(states)
        states.append({'graph':graph,'gamma':potential,'parent':parent,'move':move})
        seen[key]=index;queue.append(index)
        if len(graph)==9:reduced.append(index)
        if key==target_key:hit=index

    while queue and hit is None:
        if len(states)>=args.limit or time.monotonic()-started>=args.seconds:
            stopped='state_or_time_limit';break
        index=queue.popleft()
        row=states[index];graph=row['graph']
        for updated,move in symmetry.compensated_twists(graph):
            counts['signed_twist']+=1
            insert(updated,row['gamma'],index,{'kind':'twist',**move})
        for updated,numerator,denominator,move in reflections(graph):
            counts['safe_four_star_reflection']+=1
            insert(updated,change_factor(row['gamma'],numerator,denominator),index,move)
        if len(graph)<args.max_vertices:
            for updated,numerator,denominator,move in insertions(graph,'two_saturated'):
                counts['two_saturated_or_whole_insertion']+=1
                insert(updated,change_factor(row['gamma'],numerator,denominator),index,move)
        if len(graph)>4:
            for center in graph:
                result=contraction(graph,center)
                if result is None:continue
                updated,alpha,beta,move=result
                counts['star_contraction']+=1
                insert(updated,change_factor(row['gamma'],alpha,beta),index,move)
        processed+=1
        if processed%100==0:
            print(json.dumps({'processed':processed,'states':len(states),'queue':len(queue),
                              'nine_vertex_states':len(reduced),'seconds':time.monotonic()-started}),flush=True)
    chain=[];cursor=hit
    while cursor is not None:
        row=states[cursor]
        chain.append({'edges':symmetry.encode(row['graph']),'gamma_potential':row['gamma'],'move':row['move']})
        cursor=row['parent']
    result={'purpose':'Fresh one-negative-original-parameter PERIOD search',
            'identity':[31,3,35,1],'coordinate':['-a','a+b','a+c'],
            'original_parameter_form':[[-1,0,0],[1,1,0],[1,0,1]],
            'coefficient_transform':'(A,B,C) -> (-A+B+C,B,C)',
            'domain':'x,y,z>0; a=-x,b=x+y,c=x+z',
            'cut_domain_justification':'a+b=y>0,a+c=z>0,b+c=2x+y+z>0; initial core cut margins use r-t, not individual t',
            'initial_gamma_potential':[],'old_paths_reused':False,
            'degree_form':FULL,'half_degree_form':(2,2,2),'maximum_vertices':args.max_vertices,'minimum_vertices':4,
            'state_limit':args.limit,'time_limit':args.seconds,'state_count':len(states),'processed':processed,
            'queue':list(queue),'exhausted':not queue and hit is None,'stopped':stopped,
            'nine_vertex_state_index':reduced,'hit':hit,'hit_gamma_factor_is_one':hit is not None and not states[hit]['gamma'],
            'gamma_conflict':conflicts,'move_count':dict(counts),'elapsed_seconds':time.monotonic()-started,
            'chain':list(reversed(chain)),
            'target_mapping':symmetry.isomorphism(states[hit]['graph'],target) if hit is not None else None,
            'state':[{'edges':symmetry.encode(row['graph']),'gamma_potential':row['gamma'],
                      'parent':row['parent'],'move':row['move']} for row in states]}
    with gzip.open(WORK/f'negative-cone-period-{args.max_vertices}.json.gz','wt') as stream:
        json.dump(result,stream,separators=(',',':'))
    metadata={key:value for key,value in result.items() if key not in {'state','chain','queue','gamma_conflict','nine_vertex_state_index'}}
    metadata['nine_vertex_state_count']=len(reduced)
    print(json.dumps(metadata),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-vertices',type=int,default=10)
    parser.add_argument('--limit',type=int,default=20000)
    parser.add_argument('--seconds',type=int,default=90)
    main(parser.parse_args())
