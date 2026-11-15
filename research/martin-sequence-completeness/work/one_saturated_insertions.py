"""Finite full-cone profile and activation census for initial one-star insertions."""

from collections import Counter
import gzip
from itertools import combinations,product
import json
from pathlib import Path

import networkx as nx

from exceptional_pair import first_reduction,load_graphs
from signed_reflection_closure import reflections
from signed_star_period import strictly_positive,HALF,FULL
from star_triangle_orbit import change_factor
import weighted_symmetry as symmetry


WORK=Path(__file__).resolve().parent


def selections():
    columns=[(x,y,2-x-y) for x in range(3) for y in range(3-x)]
    ordered=[tuple(zip(*values)) for values in product(columns,repeat=3)]
    return [values for values in ordered if all(any(form) for form in values)]


def insertion(graph,triangle,beta):
    alpha=[symmetry.sub(HALF,beta[j]) for j in (2,1,0)]
    assert all(strictly_positive(form) for form in (*alpha,*beta))
    updated=graph.copy()
    for (u,v),weight in zip(combinations(triangle,2),beta):
        residual=symmetry.sub(symmetry.edge_weight(updated,u,v),weight)
        if any(residual):updated.add_edge(u,v,weight=residual)
        elif updated.has_edge(u,v):updated.remove_edge(u,v)
    center=next(i for i in range(1,len(graph)+2) if i not in graph)
    for u,weight in zip(triangle,alpha):updated.add_edge(center,u,weight=weight)
    assert all(symmetry.degree(updated,u)==FULL for u in updated)
    move={'kind':'triangle_to_star','triangle':triangle,'center':center,
          'triangle_weight':beta,'star_weight':alpha,'insertion_mode':'full_cone_initial_profile'}
    return updated,change_factor((),beta,alpha),move


def bridge_activation(graph):
    witnesses={}
    nodes=set(graph)
    for removed in combinations(sorted(graph),3):
        residual=graph.subgraph(nodes-set(removed))
        assert nx.is_connected(residual), 'Existing three-separators need a separate activation test'
        for u,v in nx.bridges(residual):
            edge=tuple(sorted((u,v)))
            for third in removed:witnesses.setdefault((edge,third),removed)
    return witnesses


def census():
    ordered=selections()
    profile_count=Counter(tuple(sorted(values)) for values in ordered)
    assert len(ordered)==138 and len(profile_count)==26
    profiles=sorted(profile_count)
    profile_index={profile:i for i,profile in enumerate(profiles)}
    graphs=load_graphs()
    result={'purpose':'All integer-coefficient positive star profiles and initial one-saturated activation',
            'coordinate':['a','b','c'],'half_degree_form':HALF,
            'ordered_selection_count':len(ordered),'unordered_profile_count':len(profiles),
            'profile':[{'index':i,'beta_multiset':profile,'ordered_count':profile_count[profile]} for i,profile in enumerate(profiles)],
            'root':[]}
    for side,(label,removed) in enumerate(((31,3),(35,1))):
        graph=first_reduction(graphs[label],removed)
        uniform=all(all(data['weight']==(1,1,1) for data in graph[u].values()) for u in graph if len(graph[u])==4)
        assert uniform
        bridge=bridge_activation(graph)
        counts=Counter();candidates=[];by_profile={}
        for triangle in combinations(sorted(graph),3):
            edges=list(combinations(triangle,2))
            available=[symmetry.edge_weight(graph,*edge) for edge in edges]
            for beta in ordered:
                saturated=[edge for edge,total,selected in zip(edges,available,beta) if total==selected]
                number=len(saturated)
                counts[f'saturation_{number}']+=1
                profile=profile_index[tuple(sorted(beta))]
                per=by_profile.setdefault(profile,Counter());per[f'saturation_{number}']+=1
                if number==0:continue
                # Source >=2-saturated insertions are already in the retained
                # closed component. Target-side >=2 seeds are new backward work.
                if number>=2 and side==0:continue
                updated,potential,move=insertion(graph,triangle,beta)
                witness=None;reflection=False
                if number==1:
                    edge=tuple(sorted(saturated[0]));third=next(u for u in triangle if u not in edge)
                    witness=bridge.get((edge,third))
                    reflection=next(reflections(updated),None) is not None
                    active=witness is not None or reflection
                    counts['one_active' if active else 'one_inactive']+=1
                    per['one_active' if active else 'one_inactive']+=1
                    if witness is not None:counts['one_center_separator']+=1
                    if reflection:counts['one_safe_reflection']+=1
                else:active=True
                candidates.append({'profile':profile,'triangle':triangle,'beta':beta,
                    'saturation_count':number,'saturated_edge':saturated,'active':active,
                    'center_separator_old_vertices':witness,'safe_reflection_active':reflection,
                    'edges':symmetry.encode(updated),'gamma_potential':potential,'move':move})
        row={'side':side,'graph_label':label,'removed_vertex':removed,'initial_edges':symmetry.encode(graph),
             'four_vertex_connected_support':True,'degree4_vertices_have_uniform_spokes':uniform,
             'count':dict(counts),'profile_count':[{'profile':i,**dict(values)} for i,values in sorted(by_profile.items())],
             'candidate':candidates}
        result['root'].append(row)
        print(json.dumps({key:value for key,value in row.items() if key not in {'candidate','profile_count','initial_edges'}}),flush=True)
    with gzip.open(WORK/'one-saturated-insertion.json.gz','wt') as stream:
        json.dump(result,stream,separators=(',',':'))
    return result


if __name__=='__main__':census()
