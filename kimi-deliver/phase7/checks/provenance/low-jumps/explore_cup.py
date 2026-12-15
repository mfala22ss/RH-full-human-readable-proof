from itertools import product

def R(t,l,u): return (t if l==0 else 0)-u
def I(lo,hi,l,u): return min(hi(l,u), hi(l,u) if lo(l,u)>0 else 0)
def F(A,Eta,l,u): return I(lambda l,u:R(-A,l,u),lambda l,u:R(2*A+Eta,l,u),l,u)
def C(A,Eta,W,b,eps,l,u):
    if eps==1: return R(2*A+Eta,l,u)
    if l==1: return W+1-u+(2*A if abs(u)<=Eta else 0)
    if l==0: return b+W+2*A
    return -u
def G(A,Eta,W,b,eps,l,u): return I(lambda l,u:R(0,l,u),lambda l,u:C(A,Eta,W,b,eps,l,u),l,u)
def H(A,l,u): return I(lambda l,u:R(-A,l,u),lambda l,u:R(A,l,u),l,u)
def jumps(A,Eta,W,b,eps):
    low=list(range(-Eta,Eta+1))
    far=list(range(b,b+W+1)) if eps==1 else list(range(-b-W,-b+1))
    return low+far

def check(p,A,Eta,W,b,signs):
    Rr=6*(A+Eta+W)
    assert b+W+Eta <= (p-3)*A
    assert Rr < b
    # third/first/second H deep point formulas
    for eps in [1,-1]:
      for l in range(4):
       # current Q based epsilon at i, previous side sign arbitrary
       for u,v in product(jumps(A,Eta,W,b,-eps),jumps(A,Eta,W,b,eps)):
        w=-u-v-1
        h=-H(A,l,w)
        dt=R(2*A+Eta,l,u)
        cs=C(A,Eta,W,b,eps,l,v)
        f=F(A,Eta,l,u)
        g=G(A,Eta,W,b,eps,l,v)
        # first side non-Q: u T sign -eps, v S sign eps
        if not (h-dt < min(-v,g)):
            return ('first base',eps,l,u,v,w,h-dt,min(-v,g))
        # second side swaps roles u variable from S, v from T. construct separately below
        if eps==1:
            # Q extras first side r=0, shifted G prev arbitrary sign ep
            for ep in [1,-1]:
             gp=G(A,Eta,W,b,ep,max(l-1,0),v) if l>=1 else 0
             shift=gp if l>=1 else 0
             if not (0 if l<1 else -u) <= f:
                return ('std F',eps,l,u,v,f)
             if not (h-dt < min(g,shift)):
                return ('first Q',ep,l,u,v,w,h-dt,min(g,shift),g,shift)
        # second base with uS and vT: formula input here swap u,v and eps perspectives
        # uS=v(old), vT=u(old), H same w
        if not (h-cs < min(-u,f)):
            return ('second base',eps,l,u,v,w,h-cs,min(-u,f),cs,f)
        if eps==-1:
            for ep in [1,-1]:
             # second Q shift H prev and F prev, eps current=-1
             hp=-H(A,max(l-1,0),w) if l>=1 else 0
             fp=F(A,Eta,max(l-1,0),u) if l>=1 else 0
             if not (0 if l<1 else -v) <= g:
                return ('std G',eps,l,u,v,g)
             if not (hp-cs < min(f,fp)):
                return ('second Q',ep,l,u,v,w,hp-cs,min(f,fp),f,fp,cs)
    return None

cases=[(101,3,1,2,150),(101,3,2,4,60),(997,3,2,4,60),(101,5,1,2,80),(11,2,1,1,40)]
for p,A,E,W,b in cases:
 try: print((p,A,E,W,b),check(p,A,E,W,b,None))
 except AssertionError: print('invalid params',(p,A,E,W,b))

def no_multiple(p,n,b):
    R=6*(A_GLOBAL+ETA_GLOBAL+W_GLOBAL) if False else n
    ys=set(range(-n,n+1))|set(range(b-n,b+n+1))|set(range(-b-n,-b+n+1))
    return all(y==0 for y in ys if y%p==0)

import sympy as sp
count=0
for p in list(sp.primerange(5,150)):
 for A in range(1,6):
  for Eta in range(0,4):
   for W in range(0,5):
    RR=6*(A+Eta+W)
    for b in range(RR+1,min((p-3)*A-W-Eta+1,RR+100)):
     if not no_multiple(p,RR,b): continue
     ans=check(p,A,Eta,W,b,None)
     if ans:
      print('FAIL',(p,A,Eta,W,b),ans);raise SystemExit(1)
     count+=1
     if count>=400:break
    if count>=400:break
   if count>=400:break
  if count>=400:break
 if count>=400:break
print('random/grid valid cases passed',count)
