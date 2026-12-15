import sympy as sp

x, y = sp.symbols("x y")
# Two channels with P_0={x}, P_1={y}; zeta_0 in q and zeta_1*x in q.
Gamma0 = 2 + 3*x + x*y
Gamma1 = 5 + 7*y
zeta0 = x**2*(1+y)
zeta1 = y**2*(2+x)
d0 = sp.expand(Gamma0*x-zeta0)
d1 = sp.expand(Gamma1*y-zeta1)
left = sp.expand(Gamma0*x*Gamma1*y)
right = sp.expand(d0*d1)
for i in range(2):
    for j in range(2):
        assert left.coeff(x, i).coeff(y, j) == right.coeff(x, i).coeff(y, j)
assert left.coeff(x, 1).coeff(y, 1) == 10
print("support/product check: all four coefficients with exponents <= (1,1) agree; top coefficient = 10")

# A W x (1+s) block model: W has two diagonal entries, |s|=2.
o0, o1, C = sp.symbols("o0 o1 C")
u0, u1, v0, v1 = sp.symbols("u0 u1 v0 v1")
l0, l1, m00, m01, m10, m11 = sp.symbols("l0 l1 m00 m01 m10 m11")
b00, b01, b10, b11 = sp.symbols("b00 b01 b10 b11")
M = sp.Matrix([
    [o0, 0, 0, 0, 0],
    [0, o1, 0, 0, 0],
    [l0, l1, 1, u0, u1],
    [m00, m01, v0, C*b00+v0*u0, C*b01+v0*u1],
    [m10, m11, v1, C*b10+v1*u0, C*b11+v1*u1],
])
B = sp.Matrix([[b00, b01], [b10, b11]])
expected = o0*o1*C**2*B.det()
assert sp.factor(M.det()-expected) == 0
print("block determinant check: det M = o0*o1*C^2*det(B), so the scalar cost is C^|s|")

# The exact final arithmetic, with t=2 channels and P_0,P_1 partitioning J.
b0, be0, be1, vo0, vo1, vC, sCard, J0, J1 = sp.symbols(
    "b0 be0 be1 vo0 vo1 vC sCard J0 J1", nonnegative=True)
t = 2
assembled = (b0 + vC + t*(vo0+vo1+sCard*vC)
             + (be0+(J0+sCard)*vC) + (be1+(J1+sCard)*vC))
target = (b0 + be0+be1 + t*(vo0+vo1+2*sCard*vC)
          + (J0+J1+1)*vC)
assert sp.expand(assembled-target) == 0
print("valuation arithmetic check: assembled sum equals the theorem budget")
