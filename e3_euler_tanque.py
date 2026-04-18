import subprocess, sys, os
for lib in ["numpy"]:
    try: __import__(lib)
    except ImportError: subprocess.check_call([sys.executable, "-m", "pip", "install", lib])

import numpy as np

# ── PARÁMETROS ──────────────────────────────
K  = 0.83
P  = 0.45
y0 = 17.9
h  = 0.25

# ── MÉTODO DE EULER ─────────────────────────
def euler(f, t0, y0, h, n):
    t = np.zeros(n+1)
    y = np.zeros(n+1)
    t[0], y[0] = t0, y0
    for i in range(n):
        y[i+1] = y[i] + h * f(t[i], y[i])
        t[i+1] = t[i] + h
    return t, y

# ── EDO: dy/dt = -K*sqrt(y) + P ─────────────
f = lambda t, y: -K * np.sqrt(max(y, 0)) + P

t, y = euler(f, 0, y0, h, 80)

# ── RESULTADOS ──────────────────────────────
print("=" * 45)
print("   E3: EULER — Tanque de Flujo (Lago Maracaibo)")
print("   dy/dt = -K*sqrt(y) + P")
print("=" * 45)
for tv in [5.0, 10.0, 15.0, 20.0]:
    idx = int(tv / h)
    print(f"  y(t={tv}) = {y[idx]:.4f} m")
print("=" * 45)

input("\nPresiona ENTER para cerrar...")
