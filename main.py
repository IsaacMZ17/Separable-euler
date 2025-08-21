
"""
Actividad 2: Comparar soluciones analíticas y numéricas (Euler)
EDO elegida (separable): dy/dt = t * y,  y(0) = 1
Solución analítica: y(t) = exp(t^2 / 2)
Aproximación numérica: Método de Euler con h = 0.2 en t en [0, 1]
"""
import numpy as np
import math
import matplotlib.pyplot as plt
import pandas as pd

def f(t, y):
    """Right-hand side of the ODE: dy/dt = t*y"""
    return t * y

def exact_solution(t):
    """Analytical solution: y(t) = exp(t^2 / 2)"""
    return math.exp(0.5 * t * t)

def euler(f, t0, y0, h, n_steps):
    """Simple explicit Euler method.
    Returns arrays of t_vals, y_vals
    """
    t_vals = [t0]
    y_vals = [y0]
    t = t0
    y = y0
    for _ in range(n_steps):
        y = y + h * f(t, y)
        t = t + h
        t_vals.append(t)
        y_vals.append(y)
    return np.array(t_vals), np.array(y_vals)

def run():
    # Problem setup
    t0, T = 0.0, 1.0
    y0 = 1.0
    h = 0.2
    n_steps = int((T - t0) / h)

    # Euler approximation
    t_eu, y_eu = euler(f, t0, y0, h, n_steps)

    # Exact solution
    y_exact = np.array([exact_solution(t) for t in t_eu])

    # Error
    err = np.abs(y_exact - y_eu)

    # Table
    df = pd.DataFrame({
        "t": t_eu,
        "Euler y_h": y_eu,
        "Exacta y(t)": y_exact,
        "Error |y - y_h|": err
    })

    # Print to console
    print(df.to_string(index=False))

    # Plot comparison
    plt.figure()
    plt.plot(t_eu, y_exact, marker="o", label="Exacta")
    plt.plot(t_eu, y_eu, marker="s", linestyle="--", label="Euler (h=0.2)")
    plt.xlabel("t")
    plt.ylabel("y(t)")
    plt.title("EDO dy/dt = t*y, y(0)=1 — Exacta vs Euler")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("comparison_plot.png", dpi=150)

    # Plot error
    plt.figure()
    plt.plot(t_eu, err, marker="o")
    plt.xlabel("t")
    plt.ylabel("Error absoluto")
    plt.title("Error absoluto |y_exacta - y_euler|")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("error_plot.png", dpi=150)

    # Save CSV
    df.to_csv("resultados.csv", index=False)

    return df

if __name__ == "__main__":
    run()
