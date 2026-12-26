import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# 1. SYSTEM PARAMETERS (Scale 1)
# =============================================================================
V0 = 50.0e3                    # Initial operational voltage (V)
r_tip = 0.1e-6                 # Cathode apex radius (m)
A_eff = 2 * np.pi * r_tip**2   # Effective hemispherical area = 6.2832e-14 m^2
J_lim = 1.0e12                 # Adopted thermal stability limit (A/m^2)

# Scale 1: Sub-nanosecond Fowler-Nordheim trigger (0 - 1.0 ns)
I_fn_mA = A_eff * J_lim * 1e3          # 62.83 mA
P_inst_W = V0 * (I_fn_mA * 1e-3)       # 3,141.59 W
t_trig_ns = 1.0                        # 1.0 ns micro-eruption window
E_inj_total_uJ = P_inst_W * 1e-9 * 1e6 # 3.1416 uJ

print(f"Scale 1 - Trigger Current I_FN: {I_fn_mA:.2f} mA")
print(f"Scale 1 - Injected Energy (1.0 ns): {E_inj_total_uJ:.4f} uJ")

# =============================================================================
# 2. FIGURE 1 (300 DPI Print Quality)
# =============================================================================
plt.rcParams['savefig.dpi'] = 300
fig, ax1 = plt.subplots(figsize=(7.2, 5.2), dpi=100)

t_ns = np.linspace(0.0, 1.5, 600)
I_pulse = np.where(t_ns <= t_trig_ns, I_fn_mA, 0.0)
E_accum = np.where(t_ns <= t_trig_ns, (P_inst_W * (t_ns * 1e-9)) * 1e6, E_inj_total_uJ)

ax1_r = ax1.twinx()

l1 = ax1.plot(t_ns, I_pulse, color='#00239c', linewidth=2.3,
              label=r'Pre-Breakdown Current $I_{FN}(t)$ ($62.83\ \mathrm{mA}$)')
ax1.fill_between(t_ns[t_ns <= t_trig_ns], 0, I_pulse[t_ns <= t_trig_ns],
                 color='#00239c', alpha=0.12)

l2 = ax1_r.plot(t_ns, E_accum, color='#d62728', linestyle='--', linewidth=2.1,
                label=r'Injected Energy $E_{inj}(t)$ ($3.1415\ \mu\mathrm{J}$)')

ax1.axvline(t_trig_ns, color='#2a9d8f', linestyle=':', linewidth=1.8)
ax1.scatter([t_trig_ns], [I_fn_mA], color='#00239c', s=45, zorder=5)
ax1_r.scatter([t_trig_ns], [E_inj_total_uJ], color='#d62728', s=50, zorder=6)

ax1.annotate('Thermal Micro-Eruption\n($t = 1.0$ ns, $P = 3,141.5$ W)\n$E_{inj} = 3.1415\\ \\mu$J',
             xy=(1.0, 42.0), xytext=(0.52, 22.0),
             arrowprops=dict(arrowstyle='->', color='black', lw=1.1),
             fontsize=8.5, weight='bold',
             bbox=dict(boxstyle='round,pad=0.38', facecolor='white', edgecolor='#b0bec5', alpha=0.95))

ax1.set_title('Scale 1: Quantum Trigger & Calorimetric Balance (0 – 1.5 ns)\n' +
              r'($r = 0.1\ \mu\mathrm{m}$, $V_0 = 50$ kV, $J_{lim} = 10^{12}\ \mathrm{A/m^2}$)',
              fontsize=10.5, weight='bold', pad=10)
ax1.set_xlabel('Elapsed Time $t$ (ns)', fontsize=10.5)
ax1.set_ylabel(r'Fowler-Nordheim Current $I_{FN}$ (mA)', color='#00239c', fontsize=10.5)
ax1_r.set_ylabel(r'Confined Thermal Energy $E_{inj}$ ($\mu\mathrm{J}$)', color='#d62728', fontsize=10.5)

ax1.set_xlim(0.0, 1.5)
ax1.set_ylim(0, 78)
ax1_r.set_ylim(0, 3.9)
ax1.grid(True, linestyle=':', alpha=0.55)

lines = l1 + l2
ax1.legend(lines, [l.get_label() for l in lines], loc='upper left', fontsize=8.5, framealpha=0.95)

plt.tight_layout()
plt.show()
