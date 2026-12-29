import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks

# ============================================================
#  DEFINICIÓN EXACTA DEL OPERADOR MERIDIANO
# ============================================================
def calcular_meridiano_complejidad(incrementos):
    N = len(incrementos)
    if N < 2:
        return 0.5, 0.5
    inc_pos = np.maximum(incrementos, 1e-9)
    A = np.cumsum(inc_pos)
    D = np.cumsum(A)
    I = np.array([np.sum(A[k:]) for k in range(N)])
    cruces = np.where(D >= I)[0]
    k_star = cruces[0] if len(cruces) > 0 else N - 1
    M = A[k_star] / A[-1]
    C = (k_star + 1) / N
    return M, C

# ============================================================
#  CONFIGURACIÓN
# ============================================================
N = 100
x = np.linspace(1, 10, N)
alphas = np.linspace(0, 10, 101)

bases = {
    r'$x$': lambda x: x,
    r'$x \log x$': lambda x: x * np.log(x),
    r'$x^2$': lambda x: x**2,
    r'$x^3$': lambda x: x**3,
    r'$x^4$': lambda x: x**4,
}

PERTURB_LOG = lambda x, a: a * np.log(x)
PERTURB_INV = lambda x, a: a / x

# ============================================================
#  CÁLCULO
# ============================================================
resultados = {}

for base_label, base_func in bases.items():
    y_base = base_func(x)
    M_base, C_base = calcular_meridiano_complejidad(np.diff(y_base))
    
    def trayectoria(perturb):
        Ms, Cs = [], []
        for a in alphas:
            y = base_func(x) + perturb(x, a)
            M, C = calcular_meridiano_complejidad(np.diff(y))
            Ms.append(M); Cs.append(C)
        return np.array(Ms), np.array(Cs)
    
    M_log, C_log = trayectoria(PERTURB_LOG)
    M_inv, C_inv = trayectoria(PERTURB_INV)
    
    da = alphas[1] - alphas[0]
    
    def velocidad(M, C):
        dM = np.diff(M) / da
        dC = np.diff(C) / da
        return np.sqrt(dM**2 + dC**2)
    
    v_log = velocidad(M_log, C_log)
    v_inv = velocidad(M_inv, C_inv)
    
    def azimut(M, C):
        dM = np.diff(M) / da
        dC = np.diff(C) / da
        return np.degrees(np.arctan2(dC, dM))
    
    th_log = azimut(M_log, C_log)
    th_inv = azimut(M_inv, C_inv)
    
    # DETECCIÓN DE TRANSICIONES: find_peaks sobre la velocidad
    # prominence=0.01 detecta picos reales, ignora ruido plano
    # distance=3 evita contar el mismo pico varias veces
    def detectar_transiciones(v, alphas):
        peaks, _ = find_peaks(v, prominence=0.01, distance=3)
        return alphas[peaks]
    
    trans_log = detectar_transiciones(v_log, alphas[:-1])
    trans_inv = detectar_transiciones(v_inv, alphas[:-1])
    
    resultados[base_label] = {
        'M_base': M_base, 'C_base': C_base,
        'M_log': M_log, 'C_log': C_log, 'v_log': v_log, 'th_log': th_log,
        'M_inv': M_inv, 'C_inv': C_inv, 'v_inv': v_inv, 'th_inv': th_inv,
        'trans_log': trans_log, 'trans_inv': trans_inv,
    }
    
    print(f"\n{'='*60}")
    print(f"BASE {base_label}")
    print(f"{'='*60}")
    print(f"Transiciones logarítmicas: {trans_log}")
    print(f"Transiciones inversas:      {trans_inv}")
    print(f"Azimut medio log:  {np.mean(th_log):+.1f}°")
    print(f"Azimut medio inv:  {np.mean(th_inv):+.1f}°")
    print(f"Separación angular: {abs(np.mean(th_log) - np.mean(th_inv)):.1f}°")

# ============================================================
#  VISUALIZACIÓN
# ============================================================
fig, axs = plt.subplots(len(bases), 3, figsize=(18, 4*len(bases)), 
                        facecolor='#1a1a1a', constrained_layout=True)

for idx, (base_label, res) in enumerate(resultados.items()):
    # Panel 1: Espacio (M,C) con tamaño = velocidad
    ax = axs[idx, 0]
    ax.set_facecolor('#1a1a1a')
    
    v_max = max(res['v_log'].max(), res['v_inv'].max(), 1e-10)
    size_log = 10 + 100 * (res['v_log'] / v_max)
    size_inv = 10 + 100 * (res['v_inv'] / v_max)
    
    ax.scatter(res['M_log'][1:], res['C_log'][1:], s=size_log, 
               c='#ffdd44', alpha=0.7, label=r'Log $\alpha \log x$', edgecolors='none')
    ax.scatter(res['M_inv'][1:], res['C_inv'][1:], s=size_inv, 
               c='#44ffff', alpha=0.7, label=r'Inv $\alpha/x$', edgecolors='none')
    ax.scatter(res['M_base'], res['C_base'], s=200, c='lime', 
               edgecolor='white', zorder=5, label=f'Base {base_label}')
    
    ax.set_title(f'Espacio (M,C) — tamaño = velocidad\n{base_label}', 
                 color='white', fontsize=11, fontweight='bold')
    ax.set_xlabel('Meridiano (M)', color='lightgray')
    ax.set_ylabel('Complejidad (C)', color='lightgray')
    ax.legend(fontsize=8, facecolor='#2a2a2a', edgecolor='gray', labelcolor='white')
    ax.grid(True, color='gray', alpha=0.2, ls='--')
    
    # Panel 2: Velocidad con picos marcados
    ax = axs[idx, 1]
    ax.set_facecolor('#1a1a1a')
    ax.plot(alphas[:-1], res['v_log'], color='#ffdd44', lw=2, label=r'$v(\alpha)$ log')
    ax.plot(alphas[:-1], res['v_inv'], color='#44ffff', lw=2, label=r'$v(\alpha)$ inv')
    
    # Marcar transiciones detectadas
    for a in res['trans_log']:
        ax.axvline(a, color='#ffdd44', alpha=0.4, lw=1.5, ls='--')
    for a in res['trans_inv']:
        ax.axvline(a, color='#44ffff', alpha=0.4, lw=1.5, ls='--')
    
    ax.set_title(f'Velocidad topológica $v(\\alpha)$ — líneas = transiciones\n{base_label}', 
                 color='white', fontsize=11, fontweight='bold')
    ax.set_xlabel(r'$\alpha$', color='lightgray')
    ax.set_ylabel(r'$v$', color='lightgray')
    ax.legend(fontsize=9, facecolor='#2a2a2a', edgecolor='gray', labelcolor='white')
    ax.grid(True, color='gray', alpha=0.2, ls='--')
    
    # Panel 3: Azimut
    ax = axs[idx, 2]
    ax.set_facecolor('#1a1a1a')
    ax.plot(alphas[:-1], res['th_log'], color='#ffdd44', lw=2, label=r'$\theta$ log')
    ax.plot(alphas[:-1], res['th_inv'], color='#44ffff', lw=2, label=r'$\theta$ inv')
    ax.set_title(f'Azimut angular $\\theta(\\alpha)$\n{base_label}', 
                 color='white', fontsize=11, fontweight='bold')
    ax.set_xlabel(r'$\alpha$', color='lightgray')
    ax.set_ylabel(r'$\theta$ (grados)', color='lightgray')
    ax.legend(fontsize=9, facecolor='#2a2a2a', edgecolor='gray', labelcolor='white')
    ax.grid(True, color='gray', alpha=0.2, ls='--')

plt.show()