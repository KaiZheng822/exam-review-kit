"""Check every final answer in the demo set with SymPy. Run: python verify.py"""
from sympy import E, Rational, diff, exp, integrate, log, pi, simplify, sin, cos, sqrt, symbols, solve

x = symbols("x", positive=True)
checks = {
    "A1": simplify(diff(x**3 * exp(2 * x), x) - x**2 * exp(2 * x) * (3 + 2 * x)) == 0,
    "A2": diff(sqrt(x), x).subs(x, 4) == Rational(1, 4),
    "A3": abs(float(Rational(1, 4) * 4.1 + 1) - 2.025) < 1e-12,
    "A4": solve(diff(x**2 + 128 / x, x), x) == [4] and (x**2 + 128 / x).subs(x, 4) == 48,
    "B1": integrate(3 * x**2 + 2 * x, (x, 0, 1)) == 2,
    "B2": integrate(sin(x) * cos(x), (x, 0, pi / 2)) == Rational(1, 2),
    "B3": integrate(x - x**2, (x, 0, 1)) == Rational(1, 6),
    "B4": simplify(integrate(x * log(x), (x, 1, E)) - (E**2 + 1) / 4) == 0,
    "Exam 1": simplify(diff(log(x**2 + 1), x) - 2 * x / (x**2 + 1)) == 0,
    "Exam 2": simplify(integrate(x * sqrt(x**2 + 5), (x, 0, 2)) - (27 - 5 * sqrt(5)) / 3) == 0,
}
for k, ok in checks.items():
    print(("OK  " if ok else "FAIL"), k)
raise SystemExit(0 if all(checks.values()) else 1)
