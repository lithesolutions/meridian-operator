# ============================================================================
# DETECCIÓN ROBUSTA EN TIEMPO REAL (Con Burn-in e Histéresis)
# ============================================================================
import numpy as np
import matplotlib.pyplot as plt

def calcular_meridiano(incrementos):
    N = len(incrementos)
    if N < 2: return 0.5
    inc_pos = np.maximum(incrementos, 1e-9)
    A = np.cumsum(inc_pos)
    D = np.cumsum(A)
    I = np.array([np.sum(A[k:]) for k in range(N)])
    cruces = np.where(D >= I)[0]
    k_star = cruces[0] if len(cruces) > 0 else N - 1
    return A[k_star] / A[-1]

def aplicar_ventana_deslizante(señal, window_size=50, step=1):
    N = len(señal)
    M_list = []
    for i in range(0, N - window_size + 1, step):
        M = calcular_meridiano(señal[i:i + window_size])
        M_list.append(M)
    return np.array(M_list)
    
# 1. Simulación de datos reales (igual que antes)
np.random.seed(42)
mu_log, sigma_log = 2.5, 0.3
tiempos_fase1 = np.random.lognormal(mu_log, sigma_log, 150)
tiempos_fase2 = np.random.lognormal(mu_log + 0.5, sigma_log + 0.2, 150) # Desgaste
tiempos_reales = np.concatenate([tiempos_fase1, tiempos_fase2])
incrementos_reales = np.abs(np.diff(tiempos_reales))

window_size = 30
M_real = aplicar_ventana_deslizante(incrementos_reales, window_size=window_size)

# 2. Parámetros de robustez industrial
mu_M_teorico = 0.7432
sigma_M_teorico = 0.0093

# Usamos 3 sigmas (99.7%) para evitar falsas alarmas por ruido aleatorio
umbral_sup = mu_M_teorico + 3 * sigma_M_teorico
umbral_inf = mu_M_teorico - 3 * sigma_M_teorico

# Detectar desviaciones puntuales
alertas_puntuales = (M_real > umbral_sup) | (M_real < umbral_inf)

# REGLA 1: Burn-in (Ignorar las primeras 2 ventanas = 60 ciclos)
burn_in = 2 * window_size
alertas_puntuales[:burn_in] = False

# REGLA 2: Histéresis (Requerir 3 alertas consecutivas para confirmar)
# Usamos convolución para contar alertas consecutivas
consecutivas_requeridas = 3
kernel = np.ones(consecutivas_requeridas)
alertas_consecutivas = np.convolve(alertas_puntuales.astype(int), kernel, mode='same') >= consecutivas_requeridas

idx_alerta_robusta = np.where(alertas_consecutivas)[0]

print("="*70)
print("DETECCIÓN ROBUSTA DE CAMBIO DE RÉGIMEN")
print("="*70)
print(f"Umbral 3-Sigma (99.7%): [{umbral_inf:.4f}, {umbral_sup:.4f}]")
print(f"Alertas puntuales totales (sin contar burn-in): {np.sum(alertas_puntuales[burn_in:])}")

if len(idx_alerta_robusta) > 0:
    # El índice real en la serie original es el índice del array M + window_size
    t_alerta_robusta = idx_alerta_robusta[0] + window_size
    print(f"\n✓ PRIMERA ALERTA ROBUSTA CONFIRMADA en ciclo #{t_alerta_robusta}")
    print(f"✓ Cambio de régimen real ocurrió en ciclo #150")
    print(f"✓ ANTICIPACIÓN REAL: {150 - t_alerta_robusta} ciclos")
else:
    print("\n⚠️ No se confirmó ningún cambio de régimen robusto.")

# ============================================================================
# VISUALIZACIÓN
# ============================================================================
t_real = np.arange(window_size, window_size + len(M_real))

fig, ax = plt.subplots(figsize=(16, 6))
ax.plot(t_real, M_real, 'b-', linewidth=1.5, label='Meridiano Observado')
ax.axhline(y=mu_M_teorico, color='gray', linestyle=':', linewidth=2, label=f'Media Teórica: {mu_M_teorico:.3f}')
ax.axhline(y=umbral_sup, color='red', linestyle='--', linewidth=2, label='Límite Control Superior (3σ)')
ax.axhline(y=umbral_inf, color='red', linestyle='--', linewidth=2, label='Límite Control Inferior (3σ)')

# Zona de burn-in
ax.axvspan(0, burn_in + window_size, color='yellow', alpha=0.2, label='Período Burn-in (Ignorar alertas)')

# Cambio real
ax.axvline(x=150, color='black', linewidth=2, linestyle='-.', label='Cambio de Régimen Real (Ciclo 150)')

# Alerta robusta
if len(idx_alerta_robusta) > 0:
    ax.axvline(x=t_alerta_robusta, color='green', linewidth=3, label=f'Alerta Robusta Confirmada (Ciclo {t_alerta_robusta})')
    # Sombrear la zona de anticipación
    ax.axvspan(t_alerta_robusta, 150, color='green', alpha=0.15)

ax.set_xlabel('Ciclo de Extracción', fontsize=12)
ax.set_ylabel('Operador Meridiano (M)', fontsize=12)
ax.set_title('Control Estadístico de Procesos (SPC) Topológico: Detección Robusta', fontsize=14, fontweight='bold')
ax.legend(loc='lower center', bbox_to_anchor=(0.5, -0.35), ncol=3, fontsize=10)
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('spc_meridiano_robusto.png', dpi=200, bbox_inches='tight')
plt.show()