"""Exact algebra checks for the ch1-quad-twist exposition; no numerical proof claim."""
import sympy as s

eta, r = s.symbols("eta r", positive=True)
lam = (2*r - 1)/3
print("three-lines lambda at r=1/2+9*eta:", s.simplify(lam.subs(r, s.Rational(1, 2) + 9*eta)))
print("three-lines exponent residual:", s.expand(4*eta - lam + 2*eta))
print("non-square pair exponent:", s.simplify(-s.Rational(3, 2) - eta + s.Rational(1, 2) + eta/2))
print("square-case triple exponent on each of a,b,u:", s.expand(-2*(s.Rational(1, 2) + eta)))
print("tail integrand exponent:", s.simplify(-s.Rational(1, 2) - eta - s.Rational(1, 2)))
print("zero-density T exponent after division:", s.simplify(2 + eta - 2*eta))
print("zero-density M,x exponent:", s.simplify(s.Rational(2, 2) - eta/2))
assert s.simplify(lam.subs(r, s.Rational(1, 2) + 9*eta) - 6*eta) == 0
assert s.simplify(-s.Rational(3, 2) - eta + s.Rational(1, 2) + eta/2 - (-1-eta/2)) == 0
