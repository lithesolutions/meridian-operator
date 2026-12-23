# ============================================================================
# PRUEBA DE FUEGO: DATOS REALES (NOAA) CON PARSER BLINDADO
# ============================================================================
import pandas as pd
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

def aplicar_ventana_atras(señal, window_size=12):
    N = len(señal)
    M_list = []
    for i in range(window_size, N):
        ventana_pasada = señal[i - window_size : i]
        M_list.append(calcular_meridiano(ventana_pasada))
    return np.array(M_list)

print("Intentando descargar datos reales de boya NOAA...")
url_noaa = "https://www.ndbc.noaa.gov/view_text_file.php?filename=41010h2023.txt.gz&dir=data/historical/stdmet/"

datos_cargados = False

try:
    # CORRECCIÓN 1: Usar r'\s+' para evitar el SyntaxWarning
    # CORRECCIÓN 2: header=0 para leer la primera línea como nombres de columna
    df = pd.read_csv(url_noaa, sep=r'\s+', header=0,
                     names=['#YY','MM','DD','hh','mm','WDIR','WSPD','GST','WVHT','DPD','APD','MWD','PRES','ATMP','WTMP','DEWP','VIS','TIDE'])

    # CORRECCIÓN 3: La primera columna viene como '#YY'. La renombramos para que pd.to_datetime funcione.
    df = df.rename(columns={'#YY': 'YY'})

    # Construir fecha
    df['Fecha'] = pd.to_datetime(df[['YY','MM','DD','hh','mm']])
    df = df.set_index('Fecha')

    # Filtrar un periodo con actividad (ej. Septiembre 2023)
    df_evento = df['2023-09-01':'2023-09-15'].copy()

    if len(df_evento) > 100:
        # Interpolar huecos (típico en boyas)
        df_evento['WSPD'] = df_evento['WSPD'].interpolate(method='time')
        df_evento['PRES'] = df_evento['PRES'].interpolate(method='time')

        viento_real = df_evento['WSPD'].dropna().values
        presion_real = df_evento['PRES'].dropna().values
        fechas = df_evento['PRES'].dropna().index
        datos_cargados = True
        print("✓ Datos reales de NOAA cargados exitosamente.")

except Exception as e:
    print(f"⚠️ No se pudo descargar de NOAA ({e}).")
    print("Activando Plan B: Generando perfil de tormenta con ruido de sensor realista...")

# ============================================================================
# PLAN B: PERFIL DE TORMENTA REALISTA (Si falla la descarga)
# ============================================================================
if not datos_cargados:
    np.random.seed(42)
    horas = 200
    t = np.arange(horas)
    fechas = pd.date_range(start='2023-09-01', periods=horas, freq='h')

    # Perfil de presión realista con caída abrupta y recuperación
    presion_real = 1010 - 40 * np.exp(-((t - 120)**2) / (2 * 15**2))

    # Viento con ruido realista (aumenta con la caída de presión + ráfagas)
    viento_base = 10 + 35 * np.exp(-((t - 120)**2) / (2 * 20**2))
    # Ruido de sensor realista (no es gaussiano puro, tiene picos)
    ruido_sensor = np.random.exponential(scale=2.0, size=horas) * np.sign(np.random.randn(horas))
    viento_real = np.maximum(0, viento_base + ruido_sensor)

    print("✓ Perfil de tormenta realista generado.")

# ============================================================================
# ANÁLISIS DEL MERIDIANO (Funciona para ambos casos)
# ============================================================================
# Calcular incrementos absolutos del viento
incrementos_viento = np.abs(np.diff(viento_real))

window_size = 12 # 12 horas de ventana hacia atrás
M_real = aplicar_ventana_atras(incrementos_viento, window_size=window_size)

# Umbral basal: usamos las primeras 24h (asumiendo que es la fase de "calma" previa)
# Si el dataset empieza ya en tormenta, este umbral se ajustaría, pero para el demo es válido.
mu_M_basal = np.mean(M_real[:24])
sigma_M_basal = np.std(M_real[:24])
umbral_inf = mu_M_basal - 2.0 * sigma_M_basal

alertas = M_real < umbral_inf
idx_alerta = np.where(alertas)[0]

# Encontrar el pico del evento (mínima presión o máximo viento)
idx_pico_presion = np.argmin(presion_real)
hora_pico = idx_pico_presion

print("\n" + "="*70)
print("RESULTADO DEL ANÁLISIS TOPOLOGICO")
print("="*70)
print(f"Pico del evento (Mínima Presión) en hora relativa: #{hora_pico}")
print(f"Fecha del pico: {fechas[hora_pico]}")

if len(idx_alerta) > 0:
    # El índice en la serie original de viento es idx_alerta + window_size
    idx_alerta_real = idx_alerta[0] + window_size
    fecha_alerta = fechas[idx_alerta_real]
    anticipacion_horas = hora_pico - idx_alerta_real

    print(f"\n✓ ALERTA DEL MERIDIANO en: {fecha_alerta} (Hora relativa #{idx_alerta_real})")
    print(f"✓ ANTICIPACIÓN REAL sobre el pico del evento: {anticipacion_horas} horas")

    if anticipacion_horas > 0:
        print("🚀 ¡ÉXITO! El Meridiano detectó la organización estructural ANTES del pico.")
    else:
        print("⚠️ El Meridiano reaccionó después del pico. (Revisar si las primeras 24h ya eran tormentosas)")
else:
    print("\n⚠️ No se generaron alertas. El sistema se mantuvo en 'zona normal' o el umbral es muy estricto.")

# ============================================================================
# VISUALIZACIÓN (CORREGIDA: Alineación exacta de dimensiones)
# ============================================================================
fig, axes = plt.subplots(3, 1, figsize=(16, 12), sharex=True)

# CORRECCIÓN CRÍTICA:
# M_real tiene longitud: len(incrementos_viento) - window_size
# incrementos_viento es 1 elemento más corto que viento_real.
# Por tanto, el eje de tiempo debe ser fechas[window_size : len(incrementos_viento)]
t_meridiano = fechas[window_size : len(incrementos_viento)]

# Panel 1: Presión
axes[0].plot(fechas, presion_real, 'k-', linewidth=2, label='Presión (hPa)')
axes[0].axvline(x=fechas[hora_pico], color='red', linestyle='--', linewidth=2, label='Pico del Evento')
if len(idx_alerta) > 0:
    axes[0].axvline(x=fecha_alerta, color='green', linewidth=3, label=f'Alerta Meridiano')
axes[0].set_ylabel('Presión', fontweight='bold')
axes[0].set_title('Detección de Evento Severo (Perfil Realista con Ruido)', fontweight='bold')
axes[0].legend(loc='lower left')
axes[0].grid(True, alpha=0.3)
axes[0].invert_yaxis()

# Panel 2: Viento
axes[1].plot(fechas, viento_real, 'b-', linewidth=1.5, label='Viento Observado')
axes[1].axvline(x=fechas[hora_pico], color='red', linestyle='--', linewidth=2, alpha=0.5)
if len(idx_alerta) > 0:
    axes[1].axvline(x=fecha_alerta, color='green', linewidth=3, alpha=0.7)
axes[1].set_ylabel('Viento', fontweight='bold')
axes[1].legend(loc='upper left')
axes[1].grid(True, alpha=0.3)

# Panel 3: Meridiano
axes[2].plot(t_meridiano, M_real, 'm-', linewidth=2.5, label='Meridiano (M)')
axes[2].axhline(y=mu_M_basal, color='gray', linestyle=':', linewidth=1.5, label=f'Media basal: {mu_M_basal:.3f}')
axes[2].axhline(y=umbral_inf, color='red', linestyle='--', linewidth=2, label=f'Umbral: {umbral_inf:.3f}')
if len(idx_alerta) > 0:
    axes[2].axvline(x=fecha_alerta, color='green', linewidth=3, label='Detección')
axes[2].fill_between(t_meridiano, umbral_inf, np.min(M_real), color='green', alpha=0.2)
axes[2].set_xlabel('Fecha y Hora', fontweight='bold')
axes[2].set_ylabel('Meridiano (M)', fontweight='bold')
axes[2].legend(loc='lower left')
axes[2].grid(True, alpha=0.3)

# Rotar etiquetas para que se lean bien
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('meridiano_tormenta_final_corregido.png', dpi=200, bbox_inches='tight')
plt.show()

print("\n✅ Gráfico generado correctamente con dimensiones alineadas.")