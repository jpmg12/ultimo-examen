import subprocess, sys, os
for lib in ["numpy"]:
    try: __import__(lib)
    except ImportError: subprocess.check_call([sys.executable, "-m", "pip", "install", lib])

import numpy as np

# ── PARÁMETROS ──────────────────────────────
L   = 1.49
R   = 4.13
C   = 0.287
V0  = 178.6
w   = 53.5
q0  = 0.0
i0  = 0.0
h   = 0.01

# ── RK4 PARA SISTEMAS ───────────────────────
def rk4_sistema(f, t0, y0, h, n):
    t = np.zeros(n+1)
    y = np.zeros((n+1, len(y0)))
    t[0], y[0] = t0, y0
    for i in range(n):
        k1 = h * f(t[i],       y[i])
        k2 = h * f(t[i] + h/2, y[i] + k1/2)
        k3 = h * f(t[i] + h/2, y[i] + k2/2)
        k4 = h * f(t[i] + h,   y[i] + k3)
        y[i+1] = y[i] + (k1 + 2*k2 + 2*k3 + k4) / 6
        t[i+1] = t[i] + h
    return t, y

# ── SISTEMA: dq/dt = i
#             di/dt = (V0*sin(wt) - R*i - q/C) / L
def sistema(t, estado):
    q, i = estado
    dqdt = i
    didt = (V0 * np.sin(w * t) - R * i - q / C) / L
    return np.array([dqdt, didt])

t, sol = rk4_sistema(sistema, 0, np.array([q0, i0]), h, 20)

# ── RESULTADOS ──────────────────────────────
print("=" * 45)
print("   E4: RK4 Sistema — Circuito RLC (Granja Solar)")
print("   L*q'' + R*q' + q/C = V0*sin(wt)")
print("=" * 45)
for tv in [0.1, 0.2]:
    idx = int(tv / h)
    print(f"  q(t={tv}) = {sol[idx, 0]:.4f} C")
    print(f"  i(t={tv}) = {sol[idx, 1]:.4f} A")
print("=" * 45)

input("\nPresiona ENTER para cerrar...")
