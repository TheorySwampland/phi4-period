"""Static compressed weighted-planar-duality probe on saved source anchors.

One NetworkX planar embedding per eligible decompletion; no orbit expansion.
Parallel dual edges retain separate gamma arguments and aggregate in the graph.
"""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import time

import networkx as nx
from barnes_target import STANDARD_PARAMETER,transform_template
from exceptional_pair import first_reduction,load_graphs
from signed_star_period import canonical,decode,strictly_positive,HALF,FULL
from star_triangle_orbit import change_factor
import weighted_symmetry as symmetry

WORK=Path(__file__).resolve().parent
SOURCE=WORK/'one-saturated-closure.json.gz'


def gamma(row):return tuple((tuple(form),power) for form,power in row['gamma_potential'])


def dual_completion(graph,embedding):
    visited=set();halfedge_face={};faces=[]
    for u in embedding:
        for v in embedding.neighbors_cw_order(u):
            if (u,v) in visited:continue
            face=embedding.traverse_face(u,v,visited)
            index=len(faces);faces.append(face)
            for a,b in zip(face,face[1:]+face[:1]):halfedge_face[a,b]=index
    dual=nx.Graph();dual.add_nodes_from(range(len(faces)+1));infinity=len(faces)
    raw=[];alpha=[];beta=[];loop=[]
    for u,v,data in graph.edges(data=True):
        a,b=halfedge_face[u,v],halfedge_face[v,u]
        old=data['weight'];new=symmetry.sub(HALF,old)
        raw.append({'primal_edge':[u,v],'dual_edge':[a,b],'alpha':old,'beta':new})
        alpha.append(old);beta.append(new)
        if a==b:loop.append(raw[-1]);continue
        dual.add_edge(a,b,weight=symmetry.add(symmetry.edge_weight(dual,a,b),new))
    if loop:return None,alpha,beta,{'faces':faces,'raw_dual_edge':raw,'loop':loop}
    completion=[]
    for u in range(len(faces)):
        weight=symmetry.sub(FULL,symmetry.degree(dual,u))
        if any(weight):dual.add_edge(u,infinity,weight=weight)
        completion.append([u,infinity,weight])
    return dual,alpha,beta,{'faces':faces,'raw_dual_edge':raw,'completion_edge':completion,
                           'infinity':infinity,'loop':[]}


def cut_check(graph):
    nodes=sorted(graph);position={u:i for i,u in enumerate(nodes)}
    edges=[(1<<position[u],1<<position[v],data['weight']) for u,v,data in graph.edges(data=True)]
    bad=[];checked=0;minimum=None
    for mask in range(1,1<<len(nodes),2):
        if not 2<=mask.bit_count()<=len(nodes)-2:continue
        margin=[-value for value in FULL]
        for u,v,weight in edges:
            if bool(mask&u)!=bool(mask&v):
                for i,value in enumerate(weight):margin[i]+=value
        checked+=1
        if not strictly_positive(margin):
            bad.append({'side':[u for i,u in enumerate(nodes) if mask>>i&1],'margin':margin})
        at_equal=sum(margin)
        minimum=at_equal if minimum is None else min(minimum,at_equal)
    return {'checked_cuts':checked,'all_strict_on_positive_cone':not bad,'bad_cut':bad,
            'minimum_margin_at_a_b_c_one':minimum}


def main(args):
    started=time.monotonic();raw=SOURCE.read_bytes();source=json.loads(gzip.decompress(raw))
    states=[row for row in source['state'] if row['side']==0];assert len(states)==3114
    known={canonical(decode(row['edges'])):(index,gamma(row)) for index,row in enumerate(states)}
    template=first_reduction(load_graphs()[35],1);targets={}
    for order in permutations(range(3)):
        target=transform_template(template,tuple(STANDARD_PARAMETER[i] for i in order))
        targets.setdefault(canonical(target),(order,target))
    counts=Counter();candidate=[];outputs=[];output_seen={};scanned=0;stopped=None
    for index,row in enumerate(states):
        if time.monotonic()-started>=args.seconds:stopped='time_limit_during_static_scan';break
        graph=decode(row['edges'])
        bad=[(u,v) for u,v,data in graph.edges(data=True)
             if not strictly_positive(data['weight']) or not strictly_positive(symmetry.sub(HALF,data['weight']))]
        for deleted in sorted(graph):
            counts['vertex_deletion']+=1
            if any(deleted not in edge for edge in bad):counts['nonpositive_decompletion']+=1;continue
            decompleted=graph.copy();decompleted.remove_node(deleted)
            counts['positive_decompletion']+=1
            planar,embedding=nx.check_planarity(decompleted)
            if not planar:counts['positive_nonplanar_decompletion']+=1;continue
            counts['positive_planar_decompletion']+=1
            updated,alpha,beta,move=dual_completion(decompleted,embedding)
            move.update(kind='compressed_weighted_planar_duality',deleted_vertex=deleted,
                        embedding_scope='one embedding from NetworkX check_planarity')
            provenance={'source_state_index':index,'source_anchor':row.get('source_anchor'),
                        'deleted_vertex':deleted,'move':move}
            if updated is None:
                counts['dual_loop_obstruction']+=1;candidate.append({**provenance,'output':None});continue
            degree_ok=all(symmetry.degree(updated,u)==FULL for u in updated)
            potential=change_factor(gamma(row),alpha,beta)
            key=canonical(updated);fullkey=(key,potential)
            if fullkey in output_seen:output=output_seen[fullkey]
            else:
                output=len(outputs);output_seen[fullkey]=output
                record={'edges':symmetry.encode(updated),'gamma_potential':potential,
                        'vertices':len(updated),'degree_regular':degree_ok,'first_source':provenance,
                        'cut_check':None,'known_source_match':None,'target_match':None}
                if key in known:
                    old,old_gamma=known[key]
                    record['known_source_match']={'state_index':old,'same_gamma':potential==old_gamma,
                        'old_gamma':old_gamma,'vertex_mapping':symmetry.isomorphism(updated,decode(states[old]['edges']))}
                if key in targets:
                    order,target=targets[key]
                    record['target_match']={'parameter_permutation':order,'gamma_one':not potential,
                                           'vertex_mapping':symmetry.isomorphism(updated,target)}
                outputs.append(record)
            candidate.append({**provenance,'output':output})
        scanned+=1
    # Exact full-cone cut checks only on distinct outputs, with the same time cap.
    checked_outputs=0
    for row in outputs:
        if time.monotonic()-started>=args.seconds:stopped='time_limit_before_all_output_cuts';break
        row['cut_check']=cut_check(decode(row['edges']));checked_outputs+=1
    result={'purpose':'Static compressed weighted planar duality on 3114 source anchors',
        'source':SOURCE.name,'source_sha256':sha256(raw).hexdigest(),'source_state_count':len(states),
        'source_states_scanned':scanned,'parameter_domain':'a,b,c>0',
        'decompletion_requirement':'0<alpha_e<2r coefficientwise on the full positive cone',
        'embedding_scope':'one embedding per eligible decompletion; not all embeddings',
        'gamma_convention':'P(new)=product Gamma(alpha_e)/Gamma(2r-alpha_e) P(old), with raw parallel dual edges separate',
        'count':dict(counts),'distinct_output_count':len(outputs),'outputs_cut_checked':checked_outputs,
        'time_limit':args.seconds,'elapsed_seconds':time.monotonic()-started,'stopped':stopped,
        'candidate':candidate,'output':outputs}
    with gzip.open(WORK/'compressed-weighted-duality.json.gz','wt') as stream:json.dump(result,stream,separators=(',',':'))
    print(json.dumps({key:value for key,value in result.items() if key not in {'candidate','output'}}),flush=True)
    for index,row in enumerate(outputs):
        print(json.dumps({'output':index,**{key:value for key,value in row.items() if key not in {'edges','first_source'}}}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--seconds',type=int,default=60)
    main(parser.parse_args())
