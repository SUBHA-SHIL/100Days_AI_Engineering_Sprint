import sympy as sp


# ==========================================
# Task 1 — Functions
# ==========================================
def f(x):
    return 3 * (x**2) + 2 * x + 5

print("--- Task 1: Function Evaluation ---")
for val in [1, 2, 3, 4]:
    print(f"f({val}) = {f(val)}")


# ==========================================
# Task 2 — Power Rule (Manual Derivatives)
# ==========================================
# Formula: d/dx [x^n] = n * x^(n-1)
#
# 1. Original:   f(x)  = x^5
#    Derivative: f'(x) = 5x^4
#
# 2. Original:   f(x)  = 4x^3
#    Derivative: f'(x) = 12x^2
#
# 3. Original:   f(x)  = 7x^2 + 5x + 9
#    Derivative: f'(x) = 14x + 5
#
# 4. Original:   f(x)  = 6x^4 + 3x^2 + 2x + 8
#    Derivative: f'(x) = 24x^3 + 6x + 2


# ==========================================
# Task 3 — Product Rule
# ==========================================
# Given: f(x) = x^2 * (x + 5)
# Formula: (u * v)' = u' * v + u * v'
#
# - First function (u):     x^2
# - Second function (v):    x + 5
# - Derivative of first (u'):  2x
# - Derivative of second (v'): 1
# - Product rule application:  (2x)(x + 5) + (x^2)(1)
# - Final simplified derivative: 2x^2 + 10x + x^2 = 3x^2 + 10x


# ==========================================
# Task 4 — Chain Rule
# ==========================================
# Given: f(x) = (2x + 3)^3
# Formula: d/dx [g(h(x))] = g'(h(x)) * h'(x)
#
# - Inner function: h(x) = 2x + 3   --> h'(x) = 2
# - Outer function: g(u) = u^3      --> g'(u) = 3u^2
# - Chain rule application: 3(2x + 3)^2 * 2
# - Final derivative:       6(2x + 3)^2


# ==========================================
# Task 5 — Partial Derivatives
# ==========================================
# Given: f(x, y) = x^2 + 4xy + 3y^2
#
# - Partial derivative wrt x (treat y as a constant):
#   df/dx = 2x + 4y
#
# - Partial derivative wrt y (treat x as a constant):
#   df/dy = 4x + 6y


# ==========================================
# Task 6 — Numerical Derivative
# ==========================================
def f_quad(x):
    return x**2

def numerical_derivative(func, x, h=0.000001):
    return (func(x + h) - func(x)) / h

def exact_derivative(x):
    return 2 * x

print("\n--- Task 6: Numerical vs. Exact Derivative ---")
for val in [2, 3, 4]:
    num_d = numerical_derivative(f_quad, val)
    exact_d = exact_derivative(val)
    diff = abs(num_d - exact_d)
    print(f"x = {val} | Numerical: {num_d:.6f} | Exact: {exact_d} | Error: {diff:.2e}")


# ==========================================
# Task 7 — Symbolic Differentiation (SymPy)
# ==========================================
print("\n--- Task 7: Symbolic Differentiation ---")
x = sp.Symbol('x')
f_sym = 5*x**4 + 3*x**3 + 2*x**2 + 7*x + 10

# Manual calculation using Power Rule:
# 5*(4x^3) + 3*(3x^2) + 2*(2x) + 7*(1) + 0 = 20x^3 + 9x^2 + 4x + 7
manual_deriv = 20*x**3 + 9*x**2 + 4*x + 7
sympy_deriv = sp.diff(f_sym, x)

print(f"Manual Derivative: {manual_deriv}")
print(f"SymPy Derivative:  {sympy_deriv}")
print(f"Exact Match:       {manual_deriv == sympy_deriv}")
