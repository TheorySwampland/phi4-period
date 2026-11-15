"""Direct finite word evaluation of the symmetric fourth-triangle moment.

Input: one half of the square integral
(-4 b A^3 + 4 pi^2 b^3 A)/(1-xq)^2, pi^2=6 zeta(2).
No expected moment value is supplied.
"""
from pathlib import Path
import json
import six_loop_square_bulk as b


def main():
    u=b.tensor('x',(0,)); t=b.tensor('q',(0,))
    beta=b.add(u,t); ell=b.add(u,b.scale(t,-1))
    W=b.add(b.scale(b.li('x',1),-1),b.li('q',1))
    A=b.add(b.scale(b.add(b.li('x',2),b.li('q',2),b.scale(b.zeta(2),-2)),2),b.mul(u,t),b.mul(ell,W))
    # The factor 1/2 from symmetry is included here before integration.
    polynomial=b.add(b.scale(b.mul(beta,b.mul(A,b.mul(A,A))),-2),
                     b.scale(b.mul(b.zeta(2),b.mul(b.mul(beta,b.mul(beta,beta)),A)),12))
    inner=b.q_integrate({'K2':polynomial})
    result=b.integrate_binary_simple(inner)
    output={'scope':'Finite word-model fourth moment; no original graph-to-word comparison asserted',
            'input':'one half square integral (-4 b A^3 + 4 pi^2 b^3 A)/(1-xq)^2; pi^2=6 zeta(2)',
            'input_term_count':len(polynomial),'q_integral_term_count':len(inner),
            'q_integral':b.encode_terms(inner),
            'MZV_words':{''.join(map(str,w)):str(c) for w,c in sorted(result.items())},
            'MZV_word_count':len(result),'weights':sorted(set(map(len,result)))}
    Path(__file__).with_name('six-loop-fourth-moment.json').write_text(json.dumps(output,indent=2)+'\n')
    print({k:v for k,v in output.items() if k not in {'q_integral','MZV_words'}})

if __name__=='__main__': main()
