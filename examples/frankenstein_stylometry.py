# ============================================================================
# VALIDACIÓN EMPÍRICA: MERIDIANO EN FILOLOGÍA (VERSIÓN CORREGIDA Y ROBUSTA)
# ============================================================================
import numpy as np
import re
import urllib.request
from collections import Counter
import math
import matplotlib.pyplot as plt

# ============================================================================
# 1. CARGA Y PREPROCESAMIENTO DEL CORPUS
# ============================================================================
print("Descargando 'Frankenstein' de Project Gutenberg...")
url = "https://www.gutenberg.org/cache/epub/84/pg84.txt"
response = urllib.request.urlopen(url)
texto_completo = response.read().decode('utf-8')

# Extraer solo el texto de la novela
start_idx = texto_completo.find("*** START OF THE PROJECT GUTENBERG EBOOK")
end_idx = texto_completo.find("*** END OF THE PROJECT GUTENBERG EBOOK")
if start_idx == -1: start_idx = texto_completo.find("*** START OF THIS PROJECT GUTENBERG")
if end_idx == -1: end_idx = texto_completo.find("*** END OF THIS PROJECT GUTENBERG")

texto_novela = texto_completo[start_idx:end_idx]

# Regex mejorado: captura "CHAPTER I", "Letter 1", "chapter 1", etc.
partes_raw = re.split(r'(?i)(?:LETTER|CHAPTER)\s+(?:[IVXLCDM]+|\d+)', texto_novela)
capitulos_raw = [c.strip() for c in partes_raw if len(c.strip()) > 2000]

# FALLBACK: Si la regex falla, dividir el texto en 20 fragmentos iguales
if len(capitulos_raw) < 5:
    print("⚠️ Advertencia: Pocos capítulos detectados. Activando división por fragmentos...")
    chunk_size = len(texto_novela) // 20
    capitulos_raw = [texto_novela[i:i+chunk_size].strip() for i in range(0, len(texto_novela), chunk_size) if len(texto_novela[i:i+chunk_size].strip()) > 2000]

print(f"✓ Segmentos de texto detectados: {len(capitulos_raw)}")

# Tokenización y limpieza
def tokenizar(texto):
    texto = texto.lower()
    texto = re.sub(r'[^a-z\s]', ' ', texto)
    return [t for t in texto.split() if len(t) > 2]

STOPWORDS = set(['the', 'and', 'was', 'but', 'not', 'you', 'all', 'can', 'had', 'her',
                 'one', 'our', 'out', 'day', 'get', 'has', 'him', 'his', 'how', 'its',
                 'may', 'new', 'now', 'old', 'see', 'two', 'way', 'who', 'boy', 'did',
                 'let', 'put', 'say', 'she', 'too', 'use', 'that', 'with', 'have', 'this',
                 'will', 'your', 'from', 'they', 'been', 'them', 'would', 'there', 'their',
                 'what', 'about', 'which', 'when', 'make', 'like', 'time', 'just', 'over',
                 'such', 'take', 'people', 'into', 'some', 'could', 'other', 'than', 'upon'])

capitulos_tokenizados = [[w for w in tokenizar(c) if w not in STOPWORDS] for c in capitulos_raw]
print(f"✓ Longitud promedio por segmento: {np.mean([len(c) for c in capitulos_tokenizados]):.0f} tokens")

# ============================================================================
# 2. OPERADOR MERIDIANO
# ============================================================================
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

# ============================================================================
# 3. VERSIÓN 1: MERIDIANO SOBRE POSICIONES DE TÉRMINOS
# ============================================================================
print("\n" + "="*70)
print("VERSIÓN 1: MERIDIANO SOBRE POSICIONES DE TÉRMINOS")
print("="*70)

meridiano_por_termino = {}
for cap in capitulos_tokenizados:
    posiciones = {}
    for pos, palabra in enumerate(cap):
        if palabra not in posiciones:
            posiciones[palabra] = []
        posiciones[palabra].append(pos)

    for palabra, pos_list in posiciones.items():
        if len(pos_list) >= 4:  # Mínimo 4 apariciones para tener 3 incrementos
            incrementos = np.diff(pos_list)
            M, C = calcular_meridiano_complejidad(incrementos)
            if palabra not in meridiano_por_termino:
                meridiano_por_termino[palabra] = []
            meridiano_por_termino[palabra].append(M)

# Promediar Meridiano por término
meridiano_promedio = {t: np.mean(vals) for t, vals in meridiano_por_termino.items() if len(vals) >= 2}

# Calcular TF-IDF clásico (fórmula suavizada correcta)
N_docs = len(capitulos_tokenizados)
df = Counter()
for cap in capitulos_tokenizados:
    df.update(set(cap))

idf = {t: math.log((N_docs + 1) / (freq + 1)) + 1 for t, freq in df.items()}

tfidf_promedio = {}
for cap in capitulos_tokenizados:
    tf = Counter(cap)
    total = len(cap)
    for t, freq in tf.items():
        tfidf_val = (freq / total) * idf.get(t, 0)
        if t not in tfidf_promedio:
            tfidf_promedio[t] = []
        tfidf_promedio[t].append(tfidf_val)

tfidf_promedio = {t: np.mean(vals) for t, vals in tfidf_promedio.items()}

# Rankings
freq_global = Counter()
for cap in capitulos_tokenizados:
    freq_global.update(cap)

top_50_freq = [t for t, _ in freq_global.most_common(50) if t in meridiano_promedio]
top_50_tfidf = sorted([t for t in tfidf_promedio if t in meridiano_promedio], key=tfidf_promedio.get, reverse=True)[:50]
bottom_50_meridiano = sorted([t for t in meridiano_promedio], key=meridiano_promedio.get)[:50]

print(f"\nTop 5 términos por FRECUENCIA (esperado: M alto, relleno):")
for t in top_50_freq[:5]:
    print(f"  {t:15s} | TF-IDF: {tfidf_promedio.get(t, 0):.4f} | Meridiano: {meridiano_promedio.get(t, 0):.4f}")

print(f"\nTop 5 términos por TF-IDF (esperado: M variable):")
for t in top_50_tfidf[:5]:
    print(f"  {t:15s} | TF-IDF: {tfidf_promedio.get(t, 0):.4f} | Meridiano: {meridiano_promedio.get(t, 0):.4f}")

print(f"\nTop 5 términos por MERIDIANO BAJO (estructuralmente agrupados):")
for t in bottom_50_meridiano[:5]:
    print(f"  {t:15s} | TF-IDF: {tfidf_promedio.get(t, 0):.4f} | Meridiano: {meridiano_promedio.get(t, 0):.4f}")

print("\n" + "-"*70)
print("ESTADÍSTICAS POR MÉTODO:")
print("-"*70)
print(f"Meridiano medio (top 50 freq):     {np.mean([meridiano_promedio.get(t, 0.5) for t in top_50_freq]):.4f}")
print(f"Meridiano medio (top 50 TF-IDF):   {np.mean([meridiano_promedio.get(t, 0.5) for t in top_50_tfidf]):.4f}")
print(f"Meridiano medio (bottom 50 Mer.):  {np.mean([meridiano_promedio.get(t, 0.5) for t in bottom_50_meridiano]):.4f}")

# ============================================================================
# 4. VERSIÓN 3: MERIDIANO SOBRE TF-IDF EN VENTANAS (DETECCIÓN DE RÉGIMEN)
# ============================================================================
print("\n" + "="*70)
print("VERSIÓN 3: DETECCIÓN DE CAMBIOS DE RÉGIMEN TEMÁTICO")
print("="*70)

vocab_comun = [t for t, f in df.items() if f >= 3 and t not in STOPWORDS][:200]
series_tfidf = {}
for termino in vocab_comun:
    serie = []
    for cap in capitulos_tokenizados:
        tf = cap.count(termino) / len(cap) if len(cap) > 0 else 0
        serie.append(tf * idf.get(termino, 0))
    series_tfidf[termino] = np.array(serie)

meridiano_regimen = {}
for termino, serie in series_tfidf.items():
    if np.sum(serie > 0) >= 3:
        incrementos = np.abs(np.diff(serie))
        if len(incrementos) >= 3:
            M, C = calcular_meridiano_complejidad(incrementos)
            meridiano_regimen[termino] = (M, C, serie)

top_regimen = sorted(meridiano_regimen.items(), key=lambda x: x[1][0])[:10]

print("\nTérminos con mayor 'régimen temático' (Meridiano más bajo):")
print(f"{'Término':<20} | {'Meridiano':<10} | {'Segmentos con presencia'}")
print("-"*70)
for termino, (M, C, serie) in top_regimen:
    caps_con_term = sum(1 for v in serie if v > 0)
    print(f"{termino:<20} | {M:<10.4f} | {caps_con_term}/{len(capitulos_tokenizados)}")

# Visualización
if top_regimen:
    termino_top, (M_top, C_top, serie_top) = top_regimen[0]
    termino_rand, (M_rand, C_rand, serie_rand) = sorted(meridiano_regimen.items(), key=lambda x: x[1][0], reverse=True)[0]

    fig, axes = plt.subplots(2, 1, figsize=(14, 8))

    axes[0].plot(range(len(serie_top)), serie_top, 'bo-', linewidth=2, markersize=8)
    axes[0].set_title(f'Término con Meridiano BAJO: "{termino_top}" (M={M_top:.4f})\nAparece en ráfagas temáticas específicas', fontsize=12, fontweight='bold')
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(range(len(serie_rand)), serie_rand, 'ro-', linewidth=2, markersize=8)
    axes[1].set_title(f'Término de control (Meridiano ALTO): "{termino_rand}" (M={M_rand:.4f})\nDistribución más uniforme/aleatoria', fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Segmento del texto', fontsize=12)
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('meridiano_filologia_regimen.png', dpi=150, bbox_inches='tight')
    plt.show()

