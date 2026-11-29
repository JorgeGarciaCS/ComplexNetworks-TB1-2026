# Veredicto: FINAL · Ronda 1
- Juez: Antigravity (Gemini) · Rama: `tf/hito2` @ `384ce90` (comparada contra `main`) · Fecha: 2026-11-29
- Pedido por: Jose Villanueva
- Decisión: CAMBIOS
- Uso de IA: Revisión final de coherencia sin ejecución de notebooks por Antigravity (Gemini) sobre `git diff main...tf/hito2`, con foco en los entregables fuera de bloque (`T11`: `README.md`, `requirements.txt`, `requirements-lock.txt`, `.gitignore`, `data/cache/`, `.github/workflows/ci.yml`; `T12`: `docs/guion_video.md`, `docs/guion_exposicion.md`), los commits `894f704` y `384ce90` sobre `docs/articulo/03-metodologia.md` / `articulo.html` / `articulo.pdf` (19 páginas), y la coherencia cruzada entre `README.md`, artículo (`00`–`08`), guiones, `AGENTS.md`, `docs/decisiones.md`, `docs/agentes/tareas.md`, salidas commiteadas de los 8 notebooks, `reports/cifras.json`, `data/metadata_descarga.json` y `data/MANIFEST.sha256`.

## Verificación
```text
.venv\Scripts\python.exe scripts/verificar_sin_ejecutar.py
01_descarga_osm.ipynb: 5 celdas de código ejecutadas
02_limpieza_y_proyeccion.ipynb: 7 celdas de código ejecutadas
03_capas_poi.ipynb: 4 celdas de código ejecutadas
04_eda_metricas_globales.ipynb: 4 celdas de código ejecutadas
05_centralidades_corredores.ipynb: 9 celdas de código ejecutadas
07_modelo_nulo.ipynb: 5 celdas de código ejecutadas
08_cortes.ipynb: 6 celdas de código ejecutadas
09_cartografia.ipynb: 5 celdas de código ejecutadas
MANIFEST: data/lima4_drive.graphml OK
MANIFEST: data/lima4_drive.gpkg OK
MANIFEST: data/lima4_distritos.gpkg OK
MANIFEST: data/lima4_pois.gpkg OK
OK

.venv\Scripts\python.exe scripts/check_cifras.py --autoprueba
autoprueba OK: detecta valores distintos y claves inexistentes

.venv\Scripts\python.exe scripts/check_cifras.py
162 claves citadas, 210 registradas, 0 errores

# Auditoría manual de coherencia final (main...tf/hito2 @ 384ce90):
- T11 (61cfe15, 6d9897b):
  - requirements.txt: 16 dependencias directas fijadas con == (sin seaborn); 100 % alineadas con
    data/metadata_descarga.json, reports/cifras.json (version.*), 03-metodologia.md y 08-anexos.md
  - data/cache/: 6 JSON limpios (4.2 MB: 4 Nominatim + 1 Overpass grafo 2026-11-29T18:38:47Z + 1 Overpass POIs 2026-11-29T18:39:45Z)
  - README.md: 12/12 cifras ancladas y coincidentes con texto visible; rtree, --desde 02, desde 01 y estructura 01–05 / 07–09 OK
  - requirements-lock.txt incluye pywinpty==3.1.2 (solo Windows) y seaborn==0.13.2 (H3); ci.yml usa Python 3.12 y comentario obsoleto (H3)
- T12 (cab294d):
  - docs/guion_video.md: 9 bloques (10:00), 1 300 palabras habladas (~10.0 min a 130 ppm), 0 cifras sin ancla, rutas en pantalla verificadas
  - docs/guion_exposicion.md: borrador de 13 diapositivas (1 063 palabras, ~7.6 min a 140 ppm) + 15 preguntas probables;
    HALLAZGO BLOQUEANTE (H1): fila D9 (línea 41) cita "10.7 % frente a 15.3 %" sin anclas <!-- CIFRA: ... -->
- Artículo (894f704, 384ce90 y cierre de Bloque C a9c685f):
  - Resumen: 239 palabras (200–250), 5 palabras clave (3–5), 0 cifras sin ancla en 00–08
  - 03-metodologia.md: definición de Spearman (rangos, nodos o aristas) y fórmula de Jaccard J(A,B) = |A ∩ B|/|A ∪ B| correctas
  - articulo.html coincide byte a byte con 00–08 (0 comentarios HTML, 0 '$' crudos); 15/15 referencias APA 7 citadas en texto
  - articulo.pdf (19 páginas, 3.7 MB): revisado visualmente; fórmula de Jaccard renderizada en pág. 5, Mapas 1–4 en orden, sin títulos huérfanos
- Coherencia global y AGENTS.md §3:
  - AGENTS.md: 11 794 caracteres CRLF / 11 605 LF (<= 12 000); docs/decisiones.md: D1–D12 cerradas y sin cifras de resultados
  - Flujo potencial vs tráfico real (AGENTS §3.9): 0 afirmaciones sobre tráfico observado o aforos en todo el repositorio
  - Integridad de cifras: hash_grafo == MANIFEST, fecha_osm == metadata_descarga, sumas distritales/POIs/top 5 % exactas
```

## Rúbrica en juego
| Criterio | Peso | Comentario |
|---|---|---|
| Construcción y calidad del dato | 15 % | Consolidado y coherente de punta a punta: 4 distritos continuos (3 973 nodos, 8 053 aristas; `simplify=True` cuantificado), `EPSG:32718`, faltantes en `maxspeed`/`lanes`/`name` por distrito, exclusión de `busway` (D12), SCC gigante (D10), imputación determinista (D6) y 349 POI integrados con trazabilidad completa (`metadata_descarga.json`, `MANIFEST.sha256`, `data/cache/`). |
| Rigor en el análisis de red | 30 % | Sólido y consistente entre notebooks, tablas, decisiones y texto: betweenness exacta de nodos y aristas por longitud y tiempo (D5), métricas globales/locales normalizadas por km²/$N$ (D3), 2 modelos nulos espaciales ($R = 30$, error `0.43 %`, D8) y cortes aleatorios vs dirigidos ($R = 30$, error `0.39 %`, D9). Los commits `894f704` y `384ce90` refuerzan la claridad metodológica al definir Spearman y dar la fórmula explícita de Jaccard. |
| Visualización y cartografía | 15 % | 4 mapas definitivos en `EPSG:32718` (escala, norte, leyenda y atribución ODbL) y 2 figuras analíticas legibles, todos citados y comentados en el artículo y ahora en orden secuencial (Mapas 1–4) en el PDF de 19 páginas. |
| Interpretación y explicabilidad | 20 % | Muy coherente entre artículo, decisiones y ambos guiones: teoría de redes espaciales (sin hubs, casi planaridad, resiliencia en corredores), territorio y barreras físicas, limitaciones (completitud, efectos de borde, ataque estático) y respeto estricto a `AGENTS.md` §3.9 (siempre flujo potencial, nunca tráfico observado). Ver matices menores de exposición en H2. |
| Reproducibilidad y código | 10 % | Fuerte cierre en T11: `requirements.txt` exacto, `data/cache/` limpia y versionada, `README.md` completo (incluye `python3-rtree`, `--desde 02` y desde `01`), `verificar_sin_ejecutar.py` y `check_cifras.py` en verde. Queda corregir **H1 (BLOQUEANTE)** en `docs/guion_exposicion.md` y los pulidos de `requirements-lock.txt` y `ci.yml` (H3). |
| Comunicación (exposición y video) | 10 % | Artículo final en PDF limpio y bien paginado; `docs/guion_video.md` listo (10 min exactos, reparto equilibrado y acciones en pantalla verificadas) y `docs/guion_exposicion.md` bien estructurado con 15 preguntas probables. Quedan pendientes propios de T12 (marcada `EN CURSO` en `tareas.md`): PPT de Dayana, ajuste final de `guion_exposicion.md`, grabación del video + enlace en `README.md`, y PR `tf/hito2 → main` con tag `tf-v1`. |

### Lista de revisión (`AGENTS.md` §3 y coherencia final)
- **§3.1–§3.7 y §3.9–§3.11:** Cumplidas en todo el Hito 2 (`01`–`09`, `README.md`, artículo `00`–`08`, `docs/decisiones.md`, `docs/guion_video.md` y `docs/guion_exposicion.md`).
- **§3.8 (ninguna cifra a mano):** Cumplida en `README.md`, `docs/articulo/00`–`08` y `docs/guion_video.md`; **incumplida en `docs/guion_exposicion.md:41` (H1)**.
- **T11:** Criterios cubiertos y coherentes con `README.md`, `requirements.txt`, `data/cache/` y la decisión de autoría en Git (`AGENTS.md` §4); ver detalle menor de `requirements-lock.txt` y `ci.yml` en H3.
- **T12:** `docs/guion_video.md` listo (ver H2 para tres pulidos verbales); `docs/guion_exposicion.md` requiere cerrar H1 antes del PR final; PPT, video/enlace en `README.md` y PR final siguen explícitamente `EN CURSO` en `docs/agentes/tareas.md`.
- **Commits `894f704` y `384ce90`:** Definición de Spearman y fórmula de Jaccard exactas, sincronizadas en `articulo.html` y correctamente renderizadas en `articulo.pdf` (pág. 5).

## Hallazgos

### H1: Cifras de resultados sin ancla (`10.7 % frente a 15.3 %`) en `docs/guion_exposicion.md` · BLOQUEANTE
- Dónde: `docs/guion_exposicion.md`, línea 41 (tabla *Contenido de las diapositivas*, fila `D9`).
- Evidencia: La fila dice ``| D9 | Cortes de vía | `fig_curvas_cortes.png` · 10.7 % frente a 15.3 % |`` sin anclas `<!-- CIFRA: ... -->`. Sin embargo, `scripts/check_cifras.py` (línea 15) vigila el patrón `docs/guion*.md`, la línea 9 del propio archivo afirma *"Todas las cifras están ancladas a `reports/cifras.json`"*, y `AGENTS.md` §3.8 / §9 exige que todo número calculado en los documentos vigilados lleve su ancla (si `cortes.f_mitad.*` cambiara tras una corrida nueva, esa línea quedaría desactualizada sin que `check_cifras.py` falle).
- Corrección: Añadir las anclas `<!-- CIFRA: cortes.f_mitad.dirigido = 10.7 -->` y `<!-- CIFRA: cortes.f_mitad.aleatorio.media = 15.3 -->` en la fila `D9`, o sustituir los números por una etiqueta descriptiva como en `D3`, `D7` y `D11` (p. ej., *"fracción a la que E cae a la mitad: dirigido frente a aleatorio"*). Una vez corregido este único punto (no requiere re-ejecutar notebooks), no queda ningún bloqueante abierto.

### H2: Tres precisiones cruzadas en los guiones (y `05-discusion.md`): Spearman nodos vs aristas, eficiencia `0.709` vs `0.8099` y "todas sobre Angamos" · MENOR
- Dónde: `docs/guion_video.md` (líneas 106–108, 112–113 y 130), `docs/guion_exposicion.md` (líneas 103–105, 109–110 y 122), `docs/articulo/00-titulo-y-resumen.md` (línea 18) y `docs/articulo/05-discusion.md` (líneas 17–19).
- Evidencia:
  1. Mientras se muestra `mapa1_corredores_aristas.png` (**aristas**) y se cita el Jaccard de **aristas** (`corr.jaccard_aristas.q5 = 0.298`), ambos guiones —y `05-discusion.md:17`— citan `0.811 <!-- CIFRA: corr.spearman_nodos = 0.811 -->` sin aclarar *"en nodos"*, existiendo `corr.spearman_aristas = 0.81` (`0.810` en `05` celda 3; `04-resultados.md:62` sí reporta ambos por separado).
  2. En ambos guiones, Jose reporta una eficiencia relativa de la red real de `0.709` en el bloque 4 (grafo dirigido) y de `0.8099` en el bloque 6 (comparación con modelos nulos), sin aclarar en el bloque 6 que ahí se evalúa sobre el **grafo simple no dirigido** (sin `oneway`), detalle que la Tabla 3 del artículo sí explicita y que un evaluador podría cuestionar como aparente inconsistencia.
  3. `guion_video.md:112` afirma *"En esta tabla están las intersecciones con más intermediación: todas sobre la avenida Angamos..."*, pero en la tabla visible de `05` celda 5 (y en la Tabla 2 del artículo) la 5.ª intersección es *Av. Paseo de la República y Av. Ricardo Palma* (solo las **cuatro primeras** —y 9 de las 10 primeras— están sobre Angamos).
- Corrección: (1) Citar `corr.spearman_aristas = 0.81` en las frases sobre tramos/aristas de los guiones (y en `05-discusion.md:17` si se re-exporta) o precisar *"en nodos"*; (2) añadir *"en su versión no dirigida"* antes de `0.8099` en el bloque 6 de ambos guiones (y opcionalmente añadirlo a *Preguntas probables*); (3) cambiar *"todas"* por *"las cuatro primeras"* (o *"casi todas"*) en `guion_video.md:112` y `guion_exposicion.md:109`.

### H3: `requirements-lock.txt` contiene dependencias específicas de Windows (`pywinpty`) y `seaborn`, y `.github/workflows/ci.yml` conserva Python 3.12 y un comentario obsoleto · MENOR
- Dónde: `requirements-lock.txt` (líneas 88 y 99), `README.md` (líneas 49–50) y `.github/workflows/ci.yml` (líneas 17, 23 y 31).
- Evidencia: `requirements-lock.txt` incluye `pywinpty==3.1.2` (solo Windows; falla al instalarse en Linux/macOS si se sigue `README.md:50`) y `seaborn==0.13.2` (retirado de `requirements.txt` en `61cfe15` por no usarse en ningún archivo, pero presente en el `.venv` al correr `uv pip freeze`). Además, `.github/workflows/ci.yml` fija `python-version: "3.12"` frente al Python `3.13` documentado en `README.md`, `AGENTS.md` §7 y `requirements.txt`, y mantiene en línea 23 `# 03 aún consulta Overpass por los POI`, comentario obsoleto desde T1.
- Corrección: Regenerar `requirements-lock.txt` desde un `.venv` limpio (sin `seaborn`) y aclarar en `README.md` y en el encabezado del lock que corresponde a Windows (o añadir `; sys_platform == "win32"` a `pywinpty`). Actualizar `.github/workflows/ci.yml` a `python-version: "3.13"` y actualizar el comentario de la línea 23 (y opcionalmente incluir `verificar_sin_ejecutar.py` en el job `cifras`).

### H4: Pequeños desajustes documentales entre `AGENTS.md`, `docs/articulo/` y `docs/decisiones.md` · MENOR
- Dónde: `AGENTS.md` (§2 líneas 40 y 43), `docs/articulo/03-metodologia.md` (línea 25), `docs/articulo/08-anexos.md` (línea 29) y `docs/decisiones.md` (D9, líneas 125–137).
- Evidencia:
  1. La tabla del pipeline en `AGENTS.md` §2 no lista `docs/img/fig_distribucion_grado.png` en las salidas de `04_eda_metricas_globales` ni `docs/img/fig_curvas_cortes.png` en las de `08_cortes`.
  2. `03-metodologia.md:25` remite al *"Anexo 8"* mientras la subsección exacta es *Anexo A* (como cita `README.md:73`), y `08-anexos.md:29–32` aún no refleja las mejoras de T11 (`requirements-lock.txt` y `data/cache/` versionada para reproducir `01` sin red).
  3. D9 en `docs/decisiones.md` no menciona explícitamente la convención de ≥ 10 nodos para puente no trivial, aunque sí está documentada en `08_cortes.ipynb`, `04-resultados.md:209` y `05-discusion.md:80`.
- Corrección: Completar esas dos salidas en la tabla de `AGENTS.md` §2 (respetando el tope de 12 000 caracteres; hoy tiene 11 794 con CRLF), anotar el umbral de 10 nodos en D9, y si se vuelve a exportar el PDF del artículo, ajustar *"Anexo 8"* → *"Anexo A"* en `03-metodologia.md:25` y mencionar `data/cache/` en `08-anexos.md`. (También actualizar `README.md:11-12` con el enlace del video y `.github/pull_request_template.md` con esta revisión `FINAL` al cerrar T12.)

## Cómo explicarlo en la exposición
Todo el Hito 2 es reproducible de extremo a extremo desde el repositorio: `requirements.txt` fija las 16 dependencias directas, la caché de Overpass versionada en `data/cache/` y los datos crudos con hash SHA-256 en `data/MANIFEST.sha256` permiten repetir el pipeline de ocho notebooks (`01`–`05` y `07`–`09`) sin conexión, y `scripts/check_cifras.py` garantiza que las cifras del artículo, el README y los guiones coincidan exactamente con las que produjo el código. La metodología define explícitamente tanto la correlación de Spearman —adecuada para la distribución sesgada de la betweenness— como el índice de Jaccard $J(A, B) = |A \cap B| / |A \cup B|$, manteniendo en todo momento la distinción entre flujo potencial y tráfico real observado.
