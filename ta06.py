import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

# === Parameter fisik ===
m = 0.25          # kg (massa kopi ~250 mL)
cp = 4180         # J/kg.K
C = m * cp        # Kapasitas panas total [J/K]
hA0 = 12.0        # W/K (tutup)
Kh  = 13.0        # W/K tambahan saat u=1
Ta0 = 25.0        # °C (ambient awal)
T0  = 90.0        # °C (kopi baru diseduh)

# === Waktu simulasi ===
t_end_min = 30.0
t = np.linspace(0, t_end_min * 60, 1201)  # detik

# === Sinyal kontrol / disturbance ===
# u(t): step buka tutup di menit ke-5; optional impulse meniup 30 detik di menit ke-10
u = np.zeros_like(t)
u[t >= 5 * 60] = 1.0

# Ta(t): optional step lingkungan lebih dingin setelah 15 menit
Ta = Ta0 * np.ones_like(t)
Ta[t >= 15 * 60] = 22.0

def dTdt(T, tt):
    # Ambil indeks waktu terdekat
    i = np.searchsorted(t, tt) - 1
    i = np.clip(i, 0, len(t)-1)
    UA = hA0 + Kh * u[i]
    return -(UA / C) * (T - Ta[i])

# Simulasi
T = odeint(lambda T_, tt: dTdt(T_, tt), T0, t).flatten()

# Plot
plt.figure(figsize=(9,6))

# Plot temperatur kopi
plt.subplot(2, 1, 1)
plt.plot(t / 60, T, label="Temperatur Kopi (°C)")
plt.xlabel("Waktu (menit)")
plt.ylabel("Temperatur (°C)")
plt.grid(True)
plt.title("Model Pendinginan Kopi")
plt.legend()

# Plot sinyal kontrol dan suhu lingkungan
plt.subplot(2, 1, 2)
plt.plot(t / 60, u, label='u(t): buka=1, tutup=0', color='orange')
plt.plot(t / 60, Ta, label='T_a(t): Suhu Lingkungan (°C)', color='green')
plt.xlabel("Waktu (menit)")
plt.ylabel("Sinyal / Suhu (°C)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()
