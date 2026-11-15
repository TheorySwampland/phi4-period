"""Exact algebra for the weighted triangle comparison in six-loop moments.

The relative homotopy proof is in six-loop-moment-comparison.md.
Run with uv run --no-project --with sympy==1.14.0 python <script>.
"""
import json
from pathlib import Path
import sympy as s

z,q,t,r,u,h,L=s.symbols('z q t r u h L',nonzero=True)
G,H=s.symbols('G H')
checks={}
def ker(b,a,c):return (a-c)/((b+a)*(b+c))
def rat(b,a,c):return (1+b)*(b+a*c)/(b*(1-a)*(1-c))
checks['triangle_inversion_density']=s.factor(z*q*ker(z*q*t,z,q)+ker(t,1/z,1/q))==0
checks['triangle_inversion_log_path']=s.factor(rat(z*q*t,z,q)-rat(t,1/z,1/q))==0
checks['fourth_power_tensor_telescope']=s.expand(G**4-H**4-(G-H)*sum(G**j*H**(3-j) for j in range(4)))==0
w=s.symbols('w',real=True)
Z=w+s.I*r;Q=w-s.I*r
jac=s.det(s.Matrix([[s.diff(Z,w),s.diff(Z,r)],[s.diff(Q,w),s.diff(Q,r)]]))
T=-L**2/4
sphere=2*L/s.I
checks['canonical_angular_coefficient']=s.simplify((sphere/T)*r**2/((Z-Q)**2*jac)-1/L)==0
U=u-1/u
for label,zz,qq,rad in [('finite',h+r*u,h+r/u,r),('infinity',u/r,1/(u*r),r)]:
 jac=s.det(s.Matrix([[s.diff(zz,r),s.diff(zz,u)],[s.diff(qq,r),s.diff(qq,u)]]))
 g=rad*U
 scalar=s.factor(jac*g**3/(zz-qq)**2)
 expected=(-1 if label=='finite' else 1)*2*r**2*U/u
 checks[label+'_fourth_moment_normal_factor']=s.factor(scalar-expected)==0
# One external triangle is compared while the other triangle and the ladder
# provide one numerator factor each. Their stripped normal factors are r*U.
for label,zz,qq,expected in [
 ('mixed_zero',r*u,r/u,-2*r**2*U/(u*(1-r*u)*(1-r/u))),
 ('mixed_one',1+r*u,1+r/u,-2*U/u),
 ('mixed_infinity',u/r,1/(u*r),2*r**2*U/(u*(u-r)*(1/u-r))),
]:
 jac=s.det(s.Matrix([[s.diff(zz,r),s.diff(zz,u)],[s.diff(qq,r),s.diff(qq,u)]]))
 scalar=jac*(r*U)**2/((zz-qq)*(1-zz)*(1-qq))
 checks[label+'_normal_factor']=s.factor(scalar-expected)==0
# On a real-axis chart away from the anchors, three numerator factors cancel
# the apparent square diagonal pole of the fourth moment.
y,x=s.symbols('y x',real=True)
zz=x+s.I*y;qq=x-s.I*y
jac=s.det(s.Matrix([[s.diff(zz,x),s.diff(zz,y)],[s.diff(qq,x),s.diff(qq,y)]]))
checks['real_axis_factor']=s.expand(jac*(zz-qq)-4*y)==0
assert all(checks.values()),checks
result={
 'scope':'New angular normalization, exact tensor telescoping and radial prefactors; relative boundary proof is separate',
 'check':checks,
 'fourth_moment_log_normal_degree':{'zero':3,'one':3,'infinity':3},
 'mixed_external_comparison_log_normal_degree':{'zero':3,'one':1,'infinity':3},
 'status':'Weighted base comparison and fourth-moment transport recorded; mixed ladder comparison requires the moving Green diagram'
}
Path(__file__).with_name('six-loop-moment-comparison.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'check_count':len(checks),'all_passed':all(checks.values())}))
