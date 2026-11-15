"""Exact support activation census for one inserted three-neighbor star."""

from collections import Counter
from itertools import combinations, product
import json
import gzip
from pathlib import Path

import networkx as nx

from exceptional_pair import first_reduction, load_graphs


WORK = Path(__file__).resolve().parent
HALF = (2, 2, 2)
ZERO = (0, 0, 0)


def activations(graph):
    vertex_set = set(graph)
    assert all(nx.is_connected(graph.subgraph(vertex_set-set(cut))) for cut in combinations(graph, 3))
    records = []
    for triangle in combinations(sorted(graph), 3):
        edges = list(combinations(triangle, 2))
        available = [graph.get_edge_data(*edge, {}).get('weight', ZERO) for edge in edges]
        if sum(any(value) for value in available) < 2:
            continue
        coordinate_choices = []
        for coordinate in range(3):
            coordinate_choices.append([
                (x, y, 2-x-y) for x in range(3) for y in range(3-x)
                if all(amount <= available[j][coordinate] for j, amount in enumerate((x,y,2-x-y)))
            ])
        for columns in product(*coordinate_choices):
            beta = list(zip(*columns))
            alpha = [tuple(2-x for x in beta[i]) for i in (2,1,0)]
            if not all(any(value) for value in alpha):
                continue
            removed = [edge for edge, total, selected in zip(edges, available, beta) if any(total) and total == selected]
            if not removed:
                cuts = []
            else:
                residual = graph.copy()
                residual.remove_edges_from(removed)
                cuts = []
                for cut in combinations(sorted(graph), 3):
                    rest = residual.subgraph(vertex_set-set(cut))
                    components = [sorted(part) for part in nx.connected_components(rest)]
                    if len(components) > 1:
                        cuts.append({'old_separator': cut, 'interior_component': sorted(components)})
            records.append({'triangle':triangle,'triangle_weight':beta,'star_weight':alpha,
                            'saturated_edge':removed,'center_separator':cuts})
    profiles = {}
    for record in records:
        key = tuple(sorted(record['triangle_weight']))
        row = profiles.setdefault(key, {'placements':0,'active_placements':0})
        row['placements'] += 1
        row['active_placements'] += bool(record['center_separator'])
    return {
        'placement_count':len(records),
        'active_placement_count':sum(bool(row['center_separator']) for row in records),
        'weight_multiset_count':len(profiles),
        'inert_weight_multiset_count':sum(not row['active_placements'] for row in profiles.values()),
        'saturation_distribution':dict(Counter(len(row['saturated_edge']) for row in records)),
        'active_saturation_distribution':dict(Counter(len(row['saturated_edge']) for row in records if row['center_separator'])),
        'weight_profile':[{'triangle_weight_multiset':key,**row} for key,row in sorted(profiles.items())],
        'placement':records,
    }


def main():
    graphs = load_graphs()
    result = {'parameter_domain':'a,b,c>0; a+b+c=r',
              'purpose':'Structural first-activation criterion, not Martin-prefix computation',
              'core':[]}
    for label,removed in [(30,3),(36,1),(31,3),(35,1)]:
        graph=first_reduction(graphs[label],removed)
        row={'source_label':label,'removed_vertex':removed,**activations(graph)}
        result['core'].append(row)
        print(json.dumps({key:value for key,value in row.items() if key not in {'placement','weight_profile'}}))
    with gzip.open(WORK/'star-activation.json.gz','wt') as stream:
        json.dump(result,stream,separators=(',',':'))


if __name__=='__main__':
    main()
