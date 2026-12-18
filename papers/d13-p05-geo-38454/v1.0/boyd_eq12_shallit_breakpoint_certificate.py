from sympy import Poly, Rational as F, Symbol, expand
t=Symbol("t")
T=F(1,128)
P=lambda z: t*z**4-z**3+(1-t)*z-t
L=lambda v: v**4-v**3+(t**2-t**3)*v-t**4

def coefs(expr):
 return Poly(expr,t).terms()

def trunc(expr,d):
 return sum(c*t**j for (j,),c in coefs(expr) if j<=d)

def abs_bound(expr,power=0):
 values=coefs(expr)
 assert all(j>=power or c==0 for (j,),c in values)
 return sum(abs(c)*T**(j-power) for (j,),c in values if c)

def root_via(low, polynomial, d0, count):
 z=F(low)
 for i in range(1,count+1):
  z-=Poly(polynomial(z),t).nth(i)/d0*t**i
 return z, 2*abs_bound(polynomial(z),count+1)

up,Eu=root_via(1,P,-2,5)
mp,Em=root_via(-1,P,-2,5)
wp,Ew=root_via(0,P,1,5)
Up,EU=root_via(1,L,1,5)

Ap=F(1,2)+t+2*t*t+F(57,8)*t**3
Bp=F(1,2)-t+t*t-F(1,8)*t**3
def amp_residual(z,amp):
 return z*z*(z*z-1)*(Up-t*z)**2 - t*(4*t*z**3-3*z*z+1-t)*amp
def amp_error(z,E_z,amp):
 return abs_bound(amp_residual(z,amp),5)+(10*E_z+5*EU)*T
EAp=amp_error(up,Eu,Ap)
EBp=amp_error(mp,Em,Bp)

def logpoly(z,order):
 return sum((-1)**(j+1)*z**j/F(j) for j in range(1,order+1))
pos=2*Ap-1
neg=2*Bp-1
lap=logpoly(pos,3)-logpoly(neg,3)
assert abs_bound(pos,1)<3 and abs_bound(neg,1)<3
ea=3*(EAp+EBp)+2*3**4/(4*(1-3*T))+abs_bound(lap-trunc(lap,3),4)
lrap=logpoly(-mp-1,4)-logpoly(up-1,4)
assert abs_bound(-mp-1,1)<1 and abs_bound(up-1,1)<1
er=2*(Eu+Em)*T+2/(5*(1-T))+abs_bound(lrap-trunc(lrap,4),5)

assert abs_bound(up-(1-t/2),1)+Eu*T**5 < F(1,50)
assert abs_bound(-mp-(1-t/2),1)+Em*T**5 < F(1,50)
assert abs_bound(wp-t,1)+Ew*T**5 < F(1,2)
assert abs_bound(Up-1)+EU*T**6 < F(1,100)
for approx,base,error in ((up,1,Eu),(mp,-1,Em),(wp,0,Ew),(Up,1,EU)):
 assert abs_bound(approx-base)+error*T**6 < F(1,50)
assert min(EAp,EBp)>0 and EAp<59 and EBp<9
assert abs_bound(Ap-F(1,2))+EAp*T**4 < F(1,20)
assert abs_bound(Bp-F(1,2))+EBp*T**4 < F(1,20)
assert ea<269 and er<23
assert trunc(lap,3)==47*t**3/6+2*t**2+4*t
assert trunc(lrap,4)==41*t**4/4+2*t**3+2*t**2
for a in range(3,128):
 b=[]
 num={0:a,1:-1,2:1-a,3:1}
 for n in range(2*a+2):
  b.append(num.get(n,0)+a*(b[n-1] if n>=1 else 0)
           +(1-a)*(b[n-3] if n>=3 else 0)+(b[n-4] if n>=4 else 0))
  if n>=2:
   d=b[n-1]**2-b[n-2]*b[n]
   assert b[n-2]>0
   if n<2*a+1:
    assert -b[n-2]<=d<0
   else:
    assert 0<d<b[n-2]
print("Uniform Taylor inequalities and all 125 exceptional a verified.",flush=True)
