import subprocess, sys, os
for lib in ["numpy"]:
    try: __import__(lib)
    except ImportError: subprocess.check_call([sys.executable, "-m", "pip", "install", lib])

import numpy as np

# ── PARÁMETROS ──────────────────────────────
k     = 0.0183
T_amb = 39.4
Q     = 1.84
T0    = 138.5
h     = 0.5

# ── MÉTODO DE EULER ─────────────────────────
def euler(f, t0, y0, h, n):
    t = np.zeros(n+1)
    y = np.zeros(n+1)
    t[0], y[0] = t0, y0
    for i in range(n):
        y[i+1] = y[i] + h * f(t[i], y[i])
        t[i+1] = t[i] + h
    return t, y

# ── EDO: dT/dt = -k(T - T_amb) + Q ─────────
f = lambda t, T: -k*(T - T_amb) + Q

t, T = euler(f, 0, T0, h, 80)

# ── RESULTADOS ──────────────────────────────
print("=" * 45)
print("   E1: EULER — Enfriamiento (Termozulia)")
print("   dT/dt = -k(T - T_amb) + Q")
print("=" * 45)
for tv in [10, 20, 30, 40]:
    idx = int(tv / h)
    print(f"  T(t={tv}) = {T[idx]:.4f} °C")
print("=" * 45)

input("\nPresiona ENTER para cerrar...")
