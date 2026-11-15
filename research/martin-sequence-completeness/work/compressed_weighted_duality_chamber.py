"""Test only the positive-chamber candidates rejected by the full-cone scan."""
from collections import Counter
from fractions import Fraction
import gzip
from hashlib import sha256
import json
import time

import networkx as nx
from chamber_escape import positive_polygon,dot
from compressed_weighted_duality import WORK,SOURCE,gamma,dual_completion
from signed_star_period import decode,strictly_positive,HALF,FULL
from star_triangle_orbit import change_factor
import weighted_symmetry as symmetry


def chamber_cuts(graph,domain):
    nodes=sorted(graph);witness=tuple(map(Fraction,domain['witness']))
    polygon=[tuple(map(Fraction,point)) for point in domain['polygon']]
    checked=0;bad=[]
    for mask in range(1,1<<len(nodes),2):
        if not 2<=mask.bit_count()<=len(nodes)-2:continue
        side={u for i,u in enumerate(nodes) if mask>>i&1};margin=symmetry.neg(FULL)
        for u,v,data in graph.edges(data=True):
            if (u in side)!=(v in side):margin=symmetry.add(margin,data['weight'])
        checked+=1
        if dot(margin,witness)<=0 or any(dot(margin,point)<0 for point in polygon):
            bad.append({'side':sorted(side),'margin':margin})
    return {'checked_cuts':checked,'all_strict_on_open_polygon':not bad,'bad_cut':bad}


def main():
    started=time.monotonic();raw=SOURCE.read_bytes();data=json.loads(gzip.decompress(raw))
    states=[row for row in data['state'] if row['side']==0];counts=Counter();obstructions=Counter()
    outputs=[];scanned=0;stopped=None
    for index,row in enumerate(states):
        if time.monotonic()-started>=55:stopped='time_limit';break
        graph=decode(row['edges'])
        bad=[(u,v,form) for u,v,edge in graph.edges(data=True)
             for form in (edge['weight'],symmetry.sub(HALF,edge['weight'])) if not strictly_positive(form)]
        for deleted in sorted(graph):
            remaining=[form for u,v,form in bad if deleted not in (u,v)]
            if not remaining:counts['previous_full_cone_case_skipped']+=1;continue
            counts['previously_rejected_decompletion']+=1
            impossible=next((form for form in remaining if max(form)<=0),None)
            if impossible is not None:
                counts['single_nonpositive_form_obstruction']+=1;obstructions[impossible]+=1;continue
            domain=positive_polygon([*remaining,(1,0,0),(0,1,0),(0,0,1)])
            if domain is None:counts['joint_polygon_infeasible']+=1;continue
            counts['positive_chamber_feasible']+=1
            decompleted=graph.copy();decompleted.remove_node(deleted)
            planar,embedding=nx.check_planarity(decompleted)
            if not planar:counts['positive_chamber_nonplanar']+=1;continue
            counts['positive_chamber_planar']+=1
            updated,alpha,beta,move=dual_completion(decompleted,embedding)
            record={'source_state_index':index,'deleted_vertex':deleted,'domain':domain,'move':move}
            if updated is not None:
                record.update(edges=symmetry.encode(updated),gamma_potential=change_factor(gamma(row),alpha,beta),
                    degree_regular=all(symmetry.degree(updated,u)==FULL for u in updated),
                    cut_check=chamber_cuts(updated,domain))
            outputs.append(record)
        scanned+=1
    result={'purpose':'Exact positive-chamber completion of the static weighted-duality scan',
        'source':SOURCE.name,'source_sha256':sha256(raw).hexdigest(),'source_state_count':len(states),
        'source_states_scanned':scanned,'count':dict(counts),
        'single_form_obstruction':[{'form':form,'decompletions':count} for form,count in sorted(obstructions.items())],
        'output':outputs,'stopped':stopped,'time_limit':55,'elapsed_seconds':time.monotonic()-started}
    with gzip.open(WORK/'compressed-weighted-duality-chamber.json.gz','wt') as stream:json.dump(result,stream,separators=(',',':'))
    print(json.dumps(result),flush=True)


if __name__=='__main__':main()
