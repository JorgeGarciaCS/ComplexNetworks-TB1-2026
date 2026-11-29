# Veredicto: B · Ronda 1
- Juez: Antigravity (Gemini) · Rama: `feature/B-analisis` @ `65e8479` · Fecha: 2026-11-29
- Pedido por: Jose Villanueva
- Decisión: APROBADO CON MENORES
- Uso de IA: Revisión sin ejecución de notebooks por Antigravity (Gemini) sobre el diff `tf/hito2...feature/B-analisis` (`T4`–`T8` y `D12`), `src/redes.py`, las salidas commiteadas de `01`–`08`, las 7 tablas en `reports/`, `reports/cifras.json` (200 claves), `docs/decisiones.md`, `README.md`, `AGENTS.md` y las figuras en `docs/img/`.

## Verificación
```text
.venv\Scripts\python.exe scripts/verificar_sin_ejecutar.py
01_descarga_osm.ipynb: 5 celdas de código ejecutadas
02_limpieza_y_proyeccion.ipynb: 7 celdas de código ejecutadas
03_capas_poi.ipynb: 4 celdas de código ejecutadas
04_eda_metricas_globales.ipynb: 4 celdas de código ejecutadas
05_centralidades_corredores.ipynb: 9 celdas de código ejecutadas
06_cartografia.ipynb: 4 celdas de código ejecutadas
07_modelo_nulo.ipynb: 5 celdas de código ejecutadas
08_cortes.ipynb: 6 celdas de código ejecutadas
MANIFEST: data/lima4_drive.graphml OK
MANIFEST: data/lima4_drive.gpkg OK
MANIFEST: data/lima4_distritos.gpkg OK
MANIFEST: data/lima4_pois.gpkg OK
OK

.venv\Scripts\python.exe scripts/check_cifras.py
9 claves citadas, 200 registradas, 0 errores

# Auditoría técnica y contraste manual de cifras y grafos:
- reports/cifras.json vs 7 CSVs y salidas commiteadas: 0 discrepancias, 0 claves huérfanas/obsoletas (200/200)
- AGENTS.md: 11 286 caracteres (<= 12 000); README.md: 9/9 anclas válidas (actualizadas tras D12: 3 871 / 97.4 %)
- 02–08 sin llamadas de red (0 palabras clave de descarga en celdas de código)
- D12 verificado: 0 aristas busway restantes en lima4_drive_centralities.graphml (3 871 nodos, 7 864 aristas)
- NetworkX 3.7 MultiDiGraph verificado: edge_betweenness_centrality devuelve tuplas (u, v, k) y asigna 0.0 a la
  arista paralela más larga (16 aristas paralelas k>0); sin atributo 'weight' (PageRank no ponderado);
  3 871 coordenadas (x, y) únicas; ox.basic_stats usa street_count > 1 (3 752 intersecciones -> 141.5 / km²)
- Validación teórica de 07: circuity_rutas de la grilla 62x62 = 1.2734 (≈ 4/π = 1.2732); error muestral S=500:
  0.43 % en 07 y 0.39 % en 08; R = 30 realizaciones en ambos con semilla fija (seed = 42 + r)
```

## Rúbrica en juego
| Criterio | Peso | Comentario |
|---|---|---|
| Rigor en el análisis de red | 30 % | Sobresaliente en T4, T5, T7 y T8: betweenness **exacta** de nodos y aristas por longitud y por tiempo (sin error de muestreo, D5 cerrada), métricas globales y locales normalizadas por km²/$N$ con `street_count` y comparación por distrito (T5, D3 cerrada), dos modelos nulos espaciales (grilla regular + aleatorio planar sobre Delaunay con $R = 30$, D8 cerrada) y simulación de cortes aleatorios ($R = 30$) vs dirigidos con la misma fórmula de eficiencia global en `src/redes.py`, dispersión (± DE) y error de muestreo declarado (`0.39 %`, D9 cerrada). Además D12 elimina acertadamente las 37 aristas exclusivas `busway` del Metropolitano. Solo requieren ajustes menores de documentación (H1, H3). |
| Interpretación y explicabilidad | 20 % | Muy bien cubierto en T6 y T8: contraste entre longitud y tiempo (Spearman `0.811` nodos / `0.810` aristas; Jaccard en top 1 % / 5 % / 10 %), contraste entre nodos y aristas críticos (`91.8 %` / `55.8 %`, Spearman `0.989`), enriquecimiento arterial (`27.1 %` base → `80.7 %` longitud / `94.7 %` tiempo, D11), análisis con POIs (sin sobreinterpretar: Spearman `0.002`), distinción clara entre flujo potencial y tráfico real (`AGENTS.md` §3.9), puentes/articulaciones (`155` / `146`; `2` no triviales en Surquillo y `0` puentes físicos OSM como corte único) y resiliencia por distrito (Miraflores más resiliente, Barranco más vulnerable). |
| Visualización y cartografía | 15 % | Las dos figuras analíticas nuevas (`docs/img/fig_distribucion_grado.png` y `docs/img/fig_curvas_cortes.png`) son claras, legibles y muestran dispersión (± 1 DE) y umbral de 0.5; los 3 mapas preliminares se regeneraron sobre la red sin `busway` (definitivos en T9). |
| Reproducibilidad y código | 10 % | Código modular y limpio (`src/redes.py` evita duplicación entre `04`, `07` y `08`), 8/8 notebooks ejecutados completos y en orden, semillas fijas (`RANDOM_SEED = 42`), `MANIFEST.sha256` 4/4 OK y `check_cifras.py` en verde con 200 cifras registradas. Queda el seguimiento de autoría Git de Dayana en T9/artículo (H4). |

### Lista de revisión (T4–T8 y `AGENTS.md` §3)
- **T4:** Cumple los 3 criterios (betweenness exacta nodos y aristas por `length` y `travel_time`, D5 cerrada, Spearman `0.811` y `0.810`).
- **T5:** Cumple los 4 criterios (globales y locales para red y 4 distritos, `street_count`, normalización por km²/$N$, `tabla_distritos.csv`, `fig_distribucion_grado.png`, D3 cerrada; ver mejora menor H3).
- **T6:** Cumple los 5 criterios (`top5_nodos.csv`, `top5_aristas.csv`, contraste nodo–arista, % arterial con D11, análisis POI, sensibilidad top 1 % / 5 % / 10 %; ver mejora menor H2).
- **T7:** Cumple los 2 criterios (grilla determinista + aleatorio espacial sobre Delaunay con $R = 30$, error `0.43 %`, comparación cuantitativa con puntaje $z$ en `modelo_nulo.csv`, D8 cerrada).
- **T8:** Cumple los 6 criterios (D9 cerrada, $R = 30$ aleatorio vs dirigido estático, error `0.39 %`, curvas con media ± DE en `curvas_cortes.csv` y `fig_curvas_cortes.png`, puentes y puntos de articulación en `puentes.csv`, resiliencia por distrito en `resiliencia_distritos.csv`, `cortes.f_mitad.*` registrados).
- **`AGENTS.md` §3 (1–11):** Cumplen todas las restricciones que toca el bloque (§3.1–§3.11; incluso tras D12 el grafo de análisis mantiene 3 871 nodos y 7 864 aristas, ≥ 3 000 y ≥ 6 000).

## Hallazgos
Sin hallazgos bloqueantes. Los siguientes hallazgos menores pueden corregirse antes de integrar `feature/B-analisis` sin necesidad de ronda 2:

### H1: Texto de `02` §5 y D6 aún cita `busway` / `maxspeed='none'` como imputado tras D12 · MENOR
- Dónde: `notebooks/02_limpieza_y_proyeccion.ipynb` (§5 markdown, líneas 526–529) y `docs/decisiones.md` (D6, líneas 88–89).
- Evidencia: En el commit `280ecf4` (D12), `02` celda 5 excluye las 37 aristas `highway=busway` antes de `ox.add_edge_speeds` (celda 6), de modo que ya no queda ninguna arista con `maxspeed` no numérico (`0` en `data/lima4_drive_proj.graphml`) y `pct.speed_imputada` es `23.9 %`. Sin embargo, el texto de `02` §5 y D6 sigue diciendo que `pct.speed_imputada` incluye *"los `busway` del Metropolitano con `maxspeed='none'`"*.
- Corrección: Actualizar esas dos frases en `02` §5 y D6 para aclarar que, tras excluir `busway` (D12), el parser `_clean_maxspeed` se conserva como garantía defensiva frente a etiquetas no numéricas y que la diferencia entre `pct.sin_maxspeed` (`24.1 %`) y `pct.speed_imputada` (`23.9 %`) proviene de medir la primera sobre el grafo descargado (8 053 aristas) y la segunda sobre el grafo de análisis (7 864 aristas).

### H2: Columnas de `highway` en `top5_nodos.csv` y `poi_count` en `top5_aristas.csv` · MENOR
- Dónde: `notebooks/05_centralidades_corredores.ipynb` (celda 3, líneas 435–440), `reports/top5_nodos.csv`, `reports/top5_aristas.csv`.
- Evidencia: T6 pide *"Tabla del top 5 % de nodos y de aristas, con nombre de vía, `highway`, distrito y `poi_count`"*. `top5_nodos.csv` incluye `calles`, `distrito`, `arterial` y `poi_count` (pero no el tipo `highway`), y `top5_aristas.csv` incluye `calle`, `tipo`, `distrito` y `arterial` (pero no `poi_count` de sus extremos `u, v`).
- Corrección: Si las tablas del artículo (T10) van a mostrar esas columnas directamente desde los CSV, añadir `tipo` (tipos `highway` incidentes) a `top5_nodos.csv` y `poi_count` (p. ej. suma en extremos `u, v`) a `top5_aristas.csv`.

### H3: Explicitar en D3 la fórmula de eficiencia global sobre `MultiDiGraph` y la distinción de circuity · MENOR
- Dónde: `docs/decisiones.md` (D3, líneas 42–53) y `notebooks/04_eda_metricas_globales.ipynb` (encabezado / §1).
- Evidencia: T5 pide cerrar D3 con *"fórmula exacta de eficiencia global sobre `MultiDiGraph`, consistente con T8"*. La definición está implementada y documentada en `src/redes.py` y `04`, pero D3 aún no explicita el uso de la longitud mínima entre aristas paralelas ni la fórmula de Latora y Marchiori ($E/E_{\text{ideal}}$). Asimismo, `04` reporta `circuity = 1.019` (a nivel de segmento, `ox.basic_stats`) mientras `07` reporta `circuity_rutas = 1.217` (a nivel de camino más corto); conviene aclarar la diferencia para evitar confusiones al redactar T10.
- Corrección: Agregar 2 líneas en D3 con la fórmula de eficiencia global sobre `MultiDiGraph` (mínimo peso en aristas paralelas) y una nota breve en `04` distinguiendo circuity de arista frente a circuity de rutas (`07`).

### H4: Autoría Git en T8 (Dayana) de cara a T11 · MENOR
- Dónde: Commit `65e8479` (`feat(cortes): ... (T8)`) en `feature/B-analisis`.
- Evidencia: `AGENTS.md` §1 y `docs/agentes/tareas.md` asignan T8 a **Dayana Gomez**, pero los 5 commits de la rama figuran bajo `Jose Villanueva <jjvillanueva.aramburu@gmail.com>`.
- Corrección: Asegurar que Dayana registre commits con su identidad Git real en Bloque C (`T9` cartografía y su sección de robustez/cartografía en `T10`/`T12`) para cumplir `AGENTS.md` §4 y T11.

## Cómo explicarlo en la exposición
Sobre el grafo dirigido de análisis (3 871 nodos y 7 864 aristas, ya sin el carril exclusivo del Metropolitano), calculamos de forma **exacta** la betweenness de nodos y aristas por longitud y por tiempo de viaje: ambos rankings coinciden fuertemente (Spearman ~0.81), pero ponderar por tiempo eleva la concentración del top 5 % en vías arteriales de 80.7 % a 94.7 % (frente al 27.1 % base), mientras que la centralidad vial casi no se correlaciona con la presencia directa de POIs en la misma intersección (Spearman 0.002). Frente a los dos modelos nulos espaciales (grilla regular y grafo aleatorio sobre Delaunay, $R = 30$), la red real tiene mucho menor agrupamiento que el grafo aleatorio (0.046 frente a 0.185) pero mayor eficiencia relativa (0.810 frente a 0.752 y 0.800 en la grilla) gracias a sus avenidas diagonales. En la simulación de cortes ($R = 30$), remover solo el 10.7 % de las aristas de mayor betweenness reduce la eficiencia global a la mitad —frente al 15.3 % ± 0.6 % ante fallas aleatorias—, siendo Barranco el distrito más vulnerable (7.5 %) y Miraflores el más resiliente (11.7 %), sin que ningún puente físico de OSM sea un corte único porque las barreras como la Vía Expresa cuentan con varios cruces paralelos.
