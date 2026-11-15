"""Extract direct sign obstructions for the chamber-reflection candidates.

This records a negative spoke witness, rather than repeating polygon search.
"""

import gzip
from hashlib import sha256
import json
from pathlib import Path

from signed_star_period import decode,strictly_positive,HALF
import weighted_symmetry as symmetry


WORK=Path(__file__).resolve().parent
SOURCE=WORK/'signed-star-period-two_saturated-10.json.gz'


def main():
    raw=SOURCE.read_bytes()
    source=json.loads(gzip.decompress(raw))
    witnesses=[]
    stars=set()
    forms=set()
    for index,row in enumerate(source['state']):
        graph=decode(row['edges'])
        for center in sorted(graph):
            adjacent=sorted(graph[center])
            if len(adjacent)!=4:continue
            for second in range(1,4):
                order=[adjacent[0],adjacent[second],*(u for u in adjacent[1:] if u!=adjacent[second])]
                old=[symmetry.edge_weight(graph,center,u) for u in order]
                new=[symmetry.sub(HALF,old[j]) for j in (1,0,3,2)]
                delta=symmetry.sub(HALF,symmetry.add(old[0],old[1]))
                if not any(delta) or all(strictly_positive(form) for form in (*old,*new)):continue
                negative=[{'neighbor':u,'form':form} for u,form in zip(order,old) if max(form)<=0 and min(form)<0]
                assert len(negative)==1,(index,center,old)
                stars.add((index,center));forms.add(tuple(negative[0]['form']))
                witnesses.append({'seed_state':index,'center':center,'neighbor_order':order,
                                  'globally_negative_spoke':negative[0]})
    result={'purpose':'Direct negative-spoke witnesses for all rejected chamber reflections',
            'source':SOURCE.name,'source_sha256':sha256(raw).hexdigest(),
            'witness_count':len(witnesses),'distinct_star_count':len(stars),
            'negative_form':sorted(forms),'witness':witnesses}
    with gzip.open(WORK/'chamber-reflection-sign.json.gz','wt') as stream:
        json.dump(result,stream,separators=(',',':'))
    print(json.dumps({key:value for key,value in result.items() if key!='witness'}))


if __name__=='__main__':main()
