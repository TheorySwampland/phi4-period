"""Exact arbitrary-chamber escape test for a saved whole-triangle orbit.

Formal moves are generated without coefficientwise sign filtering. Their
strict positivity domain is decided by rational polygon clipping on a+b+c=1.
"""

from collections import Counter
from fractions import Fraction
from functools import reduce
from hashlib import sha256
import gzip
import json
from math import gcd
from pathlib import Path
import time

import networkx as nx
import star_triangle_orbit as star
import weighted_symmetry as symmetry


WORK=Path(__file__).resolve().parent
SOURCE=WORK/'star-triangle-orbit-0-11.json.gz'
HALF=(2,2,2)
FULL=(4,4,4)


def decode(edges):
    graph=nx.Graph()
    for u,v,value in edges:graph.add_edge(u,v,weight=tuple(value))
    return graph


def dot(form,point):
    return sum(x*y for x,y in zip(form,point))


def normalized(form):
    divisor=reduce(gcd,(abs(x) for x in form),0)
    assert divisor
    return tuple(x//divisor for x in form)


def positive_polygon(forms):
    """Return a rational interior witness iff all nonzero forms can be >0."""
    if any(not any(form) for form in forms):return None
    constraints=sorted(set(normalized(form) for form in forms))
    polygon=[tuple(map(Fraction,point)) for point in [(1,0,0),(0,1,0),(0,0,1)]]
    for form in constraints:
        if not polygon:return None
        clipped=[]
        for first,second in zip(polygon,polygon[1:]+polygon[:1]):
            f,s=dot(form,first),dot(form,second)
            if f>=0:clipped.append(first)
            if f*s<0:
                t=f/(f-s)
                clipped.append(tuple((1-t)*x+t*y for x,y in zip(first,second)))
        polygon=[]
        for point in clipped:
            if not polygon or point!=polygon[-1]:polygon.append(point)
        if len(polygon)>1 and polygon[0]==polygon[-1]:polygon.pop()
    if len(polygon)<3:return None
    area=sum(first[0]*second[1]-first[1]*second[0] for first,second in zip(polygon,polygon[1:]+polygon[:1]))
    if not area:return None
    witness=tuple(sum(point[j] for point in polygon)/len(polygon) for j in range(3))
    assert all(x>0 for x in witness)
    assert all(dot(form,witness)>0 for form in constraints)
    return {'witness':[str(x) for x in witness],
            'polygon':[[str(x) for x in point] for point in polygon],
            'strict_constraint':constraints}


def main():
    started=time.monotonic()
    raw=gzip.decompress(SOURCE.read_bytes())
    seed=json.loads(raw)
    graphs=[decode(row['edges']) for row in seed['state']]
    known={star.canonical(graph):index for index,graph in enumerate(graphs)}
    assert len(known)==len(graphs)==36
    assert seed['exhausted'] and seed['maximum_vertices']==11
    star.HALF=HALF
    star.FULL=FULL
    # This process intentionally replaces the sufficient coefficientwise sign
    # tests by an exact existence test for an arbitrary open positive chamber.
    symmetry.nonnegative=lambda value:True
    star.nonnegative=lambda value:True
    counts=Counter()
    moves=[]
    escapes=[]
    for index,graph in enumerate(graphs):
        candidates=[(updated,(),(),{'kind':'twist',**move}) for updated,move in symmetry.compensated_twists(graph)]
        if len(graph)<11:candidates.extend(star.insertions(graph,False))
        if len(graph)>4:
            for center in graph:
                result=star.remove_star(graph,center)
                if result is not None:
                    updated,alpha,beta,move=result
                    candidates.append((updated,beta,alpha,move))
        for updated,numerator,denominator,move in candidates:
            kind=move['kind']
            counts[kind+'_formal']+=1
            assert all(symmetry.degree(updated,u)==FULL for u in updated)
            forms=[data['weight'] for u,v,data in updated.edges(data=True)]
            forms.extend(numerator)
            forms.extend(denominator)
            forms.extend(((1,0,0),(0,1,0),(0,0,1)))
            feasible=positive_polygon(forms)
            record={'seed_index':index,'move':move,'feasible':feasible is not None}
            if feasible is None:
                counts[kind+'_infeasible']+=1
            else:
                counts[kind+'_feasible']+=1
                key=star.canonical(updated)
                record['existing_state']=known.get(key)
                record['positive_witness']=feasible['witness']
                if key not in known:
                    counts[kind+'_escape']+=1
                    escapes.append({'seed_index':index,'move':move,'edges':symmetry.encode(updated),
                                    'factor_numerator':numerator,'factor_denominator':denominator,**feasible})
            moves.append(record)
    result={'purpose':'Exact arbitrary-positive-chamber one-step escape test',
            'source':SOURCE.name,'uncompressed_source_sha256':sha256(raw).hexdigest(),
            'seed_state_count':len(graphs),'maximum_vertices':11,'minimum_vertices':4,
            'insertion':'whole nonzero triangle bundles only',
            'domain_test':'strict positivity by exact rational polygon area on a+b+c=1',
            'convergence_cut_constraints_included':False,
            'convergence_scope':'Failure of these necessary edge/star conditions also excludes any convergent open chamber. Feasible escapes would need separate convergence treatment.',
            'move_count':dict(counts),'escape_count':len(escapes),'escape':escapes,'move':moves,
            'elapsed_seconds':time.monotonic()-started}
    with gzip.open(WORK/'chamber-escape.json.gz','wt') as stream:json.dump(result,stream,separators=(',',':'))
    print(json.dumps({key:value for key,value in result.items() if key not in {'move','escape'}}),flush=True)


if __name__=='__main__':main()
