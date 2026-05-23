import numpy as np
from sympy import symbols, diff, lambdify

x = symbols('x')

def graphical_method(f, x_min, x_max, step=0.1):
    x_vals = np.arange(x_min, x_max, step)
    y_vals = f(x_vals)
    roots = []
    for i in range(len(y_vals) - 1):
        if y_vals[i] * y_vals[i+1] < 0:
            roots.append((x_vals[i] + x_vals[i+1]) / 2)
    return x_vals, y_vals, roots

def incremental_search(f, x0, x1, delta, tol):
    results = []
    roots = []
    i = 0
    while x0 < x1:
        fx0 = f(x0)
        fx1 = f(x0 + delta)
        prod = fx0 * fx1
        results.append([i, delta, x0, x0+delta, fx0, fx1, prod])
        if prod < 0:
            roots.append((x0 + x0 + delta) / 2)
        x0 += delta
        i += 1
    return roots, results

def bisection_method(f, xl, xu, tol):
    table = []
    xr_old = 0
    for i in range(100):
        xr = (xl + xu) / 2
        fxr = f(xr)
        err = abs((xr - xr_old) / xr) * 100 if i else None
        table.append([i, xl, xu, xr, fxr, err])
        if fxr == 0 or (err is not None and err < tol):
            return xr, table
        if f(xl) * fxr < 0:
            xu = xr
        else:
            xl = xr
        xr_old = xr
    return None, table

def regula_falsi_method(f, xl, xu, tol):
    table = []
    xr_old = 0
    for i in range(100):
        fxu = f(xu)
        fxl = f(xl)
        xr = xu - (fxu * (xl - xu)) / (fxl - fxu)
        fxr = f(xr)
        err = abs((xr - xr_old) / xr) * 100 if i else None
        table.append([i, xl, xu, xr, fxl, fxu, fxr, fxl*fxr, err])
        if fxr == 0 or (err is not None and err < tol):
            return xr, table
        if fxl * fxr < 0:
            xu = xr
        else:
            xl = xr
        xr_old = xr
    return None, table

def newton_raphson_method(expr, x0, tol):
    f = lambdify(x, expr, "numpy")
    df = lambdify(x, diff(expr, x), "numpy")
    table = []
    for i in range(100):
        fx = f(x0)
        dfx = df(x0)
        if dfx == 0:
            break
        x1 = x0 - fx / dfx
        err = abs((x1 - x0) / x1) * 100 if i else None
        table.append([i, x0, fx, dfx, err])
        if err is not None and err < tol:
            return x1, table
        x0 = x1
    return None, table

def secant_method(f, x0, x1, tol):
    table = []
    for i in range(100):
        fx0 = f(x0)
        fx1 = f(x1)
        if fx1 - fx0 == 0:
            break
        x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
        err = abs((x2 - x1) / x2) * 100 if i else None
        table.append([i, x0, x1, x2, fx0, fx1, err])
        if err is not None and err < tol:
            return x2, table
        x0, x1 = x1, x2
    return None, table
