"""Find a direct insertion witness among the new alternating-exposure lower states.

This examines only new_lower_state_index; it does not extend any orbit or
replay the preceding source paths.
"""

import gzip
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

import networkx as nx

from signed_star_period import canonical,decode,contraction
from star_triangle_orbit import change_factor
from weighted_symmetry import edge_weight,sub,isomorphism,encode


WORK=Path(__file__).resolve().parent
SOURCES=('signed-star-period-two_saturated-10.json.gz',
         'two-star-targeted.json.gz','alternating-star-exposure.json.gz')


def edge_dict(graph):
    return {tuple(sorted((u,v))):data['weight'] for u,v,data in graph.edges(data=True)}


def main():
    records=[];provenance=[]
    for name in SOURCES:
        raw=(WORK/name).read_bytes()
        records.append(json.loads(gzip.decompress(raw)))
        provenance.append({'file':name,'sha256':sha256(raw).hexdigest()})
    states=records[0]['state']+records[1]['new_state']+records[2]['new_state']
    assert len(records[0]['state'])+len(records[1]['new_state'])==records[2]['known_closed_reduction_states']
    initial=decode(records[0]['state'][0]['edges'])
    initial_key=canonical(initial)
    candidates=records[2]['new_lower_state_index']
    checked=0;contractions=0;matches=0
    first_witness=None
    selected_witness=None
    for index in candidates:
        row=states[index];graph=decode(row['edges'])
        assert len(graph)==10
        checked+=1
        for center in sorted(graph):
            result=contraction(graph,center)
            if result is None:continue
            contractions+=1
            reduced,alpha,beta,move=result
            if canonical(reduced)!=initial_key:continue
            mapping=isomorphism(reduced,initial)
            assert mapping is not None
            matches+=1
            potential=tuple((tuple(form),count) for form,count in row['gamma_potential'])
            final_potential=change_factor(potential,alpha,beta)
            assert not final_potential
            mapped_neighbors=[mapping[u] for u in move['triangle']]
            fresh_center=next(u for u in range(1,len(initial)+2) if u not in initial)
            rebuilt=initial.copy()
            triangle=[]
            for (u,v),selected in zip(combinations(mapped_neighbors,2),beta):
                old=edge_weight(initial,u,v)
                residual=sub(old,selected)
                triangle.append({'edge':sorted((u,v)),'old_weight':old,'selected_weight':selected,
                                 'residual_weight':residual,'saturated':old==selected})
                if any(residual):rebuilt.add_edge(u,v,weight=residual)
                elif rebuilt.has_edge(u,v):rebuilt.remove_edge(u,v)
            for u,value in zip(mapped_neighbors,alpha):rebuilt.add_edge(fresh_center,u,weight=value)
            full_mapping={**mapping,center:fresh_center}
            assert len(set(full_mapping.values()))==len(graph)
            relabeled=nx.relabel_nodes(graph,full_mapping)
            assert set(relabeled)==set(rebuilt) and edge_dict(relabeled)==edge_dict(rebuilt)
            witness={'new_lower_global_index':index,'new_lower_local_index':index-records[2]['known_closed_reduction_states'],
                     'source_gamma_potential':potential,'contracted_center':center,'contraction':move,
                     'contracted_to_initial_isomorphism':mapping,'after_contraction_gamma_potential':final_potential,
                     'mapped_neighbor_order':mapped_neighbors,'fresh_center_on_initial':fresh_center,
                     'inverse_insertion_triangle':triangle,'inverse_insertion_star_weight':alpha,
                     'saturation_count':sum(item['saturated'] for item in triangle),
                     'lower_to_reconstructed_isomorphism':full_mapping,'reconstructed_edges':encode(rebuilt)}
            if first_witness is None:first_witness=witness
            if witness['saturation_count']==1:
                selected_witness=witness;break
        if selected_witness is not None:break
    witness=selected_witness or first_witness
    result={'purpose':'Direct positive-star contraction and inverse-insertion witness for a new lower state',
            'source':provenance,'state_index_convention':'base.state + targeted.new_state + alternating.new_state',
            'known_closed_reduction_states':records[2]['known_closed_reduction_states'],
            'candidate_new_lower_states':len(candidates),'new_lower_states_examined':checked,
            'positive_contractions_examined':contractions,'direct_initial_matches_seen':matches,
            'witness_found':witness is not None,'witness':witness}
    (WORK/'new-lower-insertion-witness.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:value for key,value in result.items() if key not in {'source','witness'}}))
    if witness is not None:
        print(json.dumps({key:witness[key] for key in ['new_lower_global_index','contracted_center','mapped_neighbor_order','inverse_insertion_triangle','inverse_insertion_star_weight','saturation_count']}))


if __name__=='__main__':main()
