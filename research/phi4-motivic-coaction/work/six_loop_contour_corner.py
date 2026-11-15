"""Exact algebra for the finite six-loop joint contour corner.

This checks coefficient and chart identities, not a graph-to-word theorem.
"""
from pathlib import Path
import json
import sympy as s

a,b,tau=s.symbols('a b tau',nonzero=True)
U,V,T=s.symbols('U V T')
a0,a1,c0,c1,p2=s.symbols('alpha0 alpha1 gamma0 gamma1 pi2')
u=-a*U
v=b*V
k=(a*U+b*V)/(a+b)
A=b*a0+a*a1
C=b*c0+a*c1
b1=u-v
b2=-u*v*b1/2
D=-(b2*(A*A-p2*b1*b1)+2*A*C*b1)/((a+b)*a*b)
S=2*b*V*a0*c0/a
expected=2*k*(a1*c0+a0*c1+(a/b)*a1*c1)+2*b*T*a0*c0+(U*V*k/2)*(A*A-p2*(a+b)**2*k*k)
checks={}
checks['k_divided_difference']=s.factor((k-V-a*T).subs(U,V+(a+b)*T))==0
checks['full_subtracted_corner']=s.factor((D-S-expected).subs(U,V+(a+b)*T))==0
checks['half_jump_coefficient']=s.factor(-b2/((a+b)*a*b)-U*V*k/2)==0
jac=s.det(s.Matrix([[s.diff(b*tau,tau),s.diff(b*tau,b)],[0,1]]))
checks['corner_jacobian']=jac==b
# The formal logarithmic coefficient in Phi_2 is the same on both banks.
Lh,Lk=s.symbols('Lh Lk')
L=Lh+Lk
coef_h=-Lh**3+s.Rational(3,2)*L*Lh**2-s.Rational(1,2)*L**2*Lh
coef_k=Lk**3-s.Rational(3,2)*L*Lk**2+s.Rational(1,2)*L**2*Lk
expected_log=Lh*Lk*(Lh-Lk)/2
checks['ladder_branch_log_h']=s.expand(coef_h-expected_log)==0
checks['ladder_branch_log_k']=s.expand(coef_k-expected_log)==0
# Exact cutoff-coordinate cylinder, represented in the db,d tau basis.
F,J=s.symbols('F J')
c=1-tau*(1+b)
bR=b*c
PR=b*c*(F+tau*J)
coeff_b=s.expand(PR*s.diff(bR,b)-b*F)
coeff_tau=s.expand(PR*s.diff(bR,tau))
K=-(2+3*b)+tau*(1+b)*(1+2*b)
checks['cutoff_db_coefficient']=s.expand(coeff_b-b*tau*(K*F+c*(1-tau*(1+2*b))*J))==0
checks['cutoff_dtau_coefficient']=s.expand(coeff_tau+b*b*c*(1+b)*(F+tau*J))==0
# Endpoint normal factor before replacing db by b dlog b.
e,Vv,Gg,Delta=s.symbols('e Vv Gg Delta')
endpoint=(b*Gg/b**2)*(4*(b*Delta)**2-p2*(b*Vv)**2/3)
checks['endpoint_normal_factor']=s.factor(endpoint-b*Gg*(4*Delta**2-p2*Vv**2/3))==0
assert all(checks.values()),checks
out={
 'scope':'Finite coefficient algebra and blowup Jacobians for the word contour; no original graph comparison is certified',
 'check':checks,
 'check_count':len(checks),
 'all_passed':all(checks.values()),
 'subtracted_top_form_normal_factor':'b^2*tau in the relative logarithmic top-form basis',
 'endpoint_one_form_normal_factor':'b^2 in the logarithmic one-form basis',
 'cutoff_difference_normal_factor':'b^2*tau, with angular cutoff a=b*tau',
 'geometric_argument':'six-loop-contour-corner.md'
}
Path(__file__).with_name('six-loop-contour-corner.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'check_count':len(checks),'all_passed':all(checks.values())}))
