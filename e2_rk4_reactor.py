import subprocess, sys, os
for lib in ["numpy"]:
    try: __import__(lib)
    except ImportError: subprocess.check_call([sys.executable, "-m", "pip", "install", lib])

import numpy as np

# ── PARÁMETROS ──────────────────────────────
k  = 0.2351
C0 = 34.7
h  = 0.2

# ── MÉTODO RK4 ──────────────────────────────
def runge_kutta_4(f, t0, y0, h, n):
    t = np.zeros(n+1)
    y = np.zeros(n+1)
    t[0], y[0] = t0, y0
    for i in range(n):
        k1 = h * f(t[i],       y[i])
        k2 = h * f(t[i] + h/2, y[i] + k1/2)
        k3 = h * f(t[i] + h/2, y[i] + k2/2)
        k4 = h * f(t[i] + h,   y[i] + k3)
        y[i+1] = y[i] + (k1 + 2*k2 + 2*k3 + k4) / 6
        t[i+1] = t[i] + h
    return t, y

# ── EDO: dC/dt = -k * C^1.5 ─────────────────
f = lambda t, C: -k * C**1.5

t, C = runge_kutta_4(f, 0, C0, h, 40)

# ── RESULTADOS ──────────────────────────────
print("=" * 45)
print("   E2: RK4 — Reactor Polímeros (El Tablazo)")
print("   dC/dt = -k * C^1.5")
print("=" * 45)
for tv in [2.0, 4.0, 6.0, 8.0]:
    idx = int(tv / h)
    print(f"  C(t={tv}) = {C[idx]:.4f} mol/L")
print("=" * 45)

input("\nPresiona ENTER para cerrar...")
