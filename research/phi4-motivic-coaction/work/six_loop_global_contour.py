"""Finite algebra for the global contour of the word-ladder model.

This verifies local coefficients and Jacobians, not graph-to-word transport.
Run with uv run --no-project --with sympy==1.14.0 python <script>.
"""
import json
from pathlib import Path
import sympy as s

x, y, R, z = s.symbols('x y R z', nonzero=True)
a, b = s.symbols('a b', positive=True)
u, v, A0, C0, dA, dC, k = s.symbols('u v A0 C0 dA dC k')
logeps, B, p, theta, F = s.symbols('logeps B p theta F', real=True)
L, Z = s.symbols('L Z')
checks = {}
# A mixed word numerator is divided by this angular denominator.
angular = 1/(z*(z-R/z)*(1-z)*(1-R/z))
checks['mixed_measure_pullback'] = s.factor(angular.subs({z:x,R:x*y})*x - 1/((x-y)*(1-x)*(1-y))) == 0
checks['angular_endpoint_residue'] = s.factor(s.limit((z-1)*angular,z,1)+1/(R-1)**2) == 0
checks['angular_origin_order'] = s.limit(angular/z,z,0) == 1/R**2
avg = s.integrate((v*(logeps+s.I*theta)+B)**2,(theta,-p,p))/(2*p)
checks['arc_average'] = s.expand(avg - ((v*logeps+B)**2-p**2*v**2/3)) == 0
h = s.symbols('h',positive=True)
primitive = -F*(v*s.log(h)+B)**2
checks['subtraction_primitive'] = s.simplify(-s.diff(primitive,h)-2*F*v*(v*s.log(h)+B)/h)==0
# Exact cancellation of the potentially nonuniform 1/a term.
full = 2*k*(A0+dA)*(C0+dC)/(a*b)-2*(v/b)*A0*C0/(a*b)
resolved = 2/(a*b)*(k*(dA*C0+A0*dC+dA*dC)+(k-v/b)*A0*C0)
checks['uniform_corner_decomposition'] = s.expand(full-resolved)==0
checks['normal_coefficient_identity'] = s.factor((v-u)/(a+b)-v/b-(-b*u-a*v)/(b*(a+b)))==0
# Leading simultaneous corner (fixed positive a/b).
Ac=(a+b)*L
Cc=-6*Z*(a+b)
bc=-(a+b)
Dc=-2*Ac*Cc*bc/((a+b)*a*b)
Sc=-12*Z*b*L/a
checks['corner_leading_remainder'] = s.factor(Dc-Sc+12*Z*(a/b+2)*L)==0
assert all(checks.values()), checks
result={
 'scope':'Exact contour algebra on the finite word-ladder model; no canonical graph-to-word comparison is certified',
 'check':checks,
 'joint_corner_bound':'|D-S| <= C*(1+|log(a)|+|log(b)|)^K for 0<a<=b<1/2',
 'large_y_integrated_bound':'integral_(1/y)^1 |D-S| dx + |E(y)| <= C*y^(-2)*(1+log(y))^8',
 'endpoint_arc':'F0(R)*((v*log(epsilon)+B(v))^2-pi^2*v^2/3)',
 'analytic_word_identity_status':'Full ordinary contour deformation and boundary estimate recorded in six-loop-global-contour.md; limiting realization diagram remains open',
 'graph_identity_status':'Unproved: actual total graph-to-ladder comparison and signed bulk identity remain open'
}
Path(__file__).with_name('six-loop-global-contour.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'check_count':len(checks),'all_passed':all(checks.values())}))
