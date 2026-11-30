# 8. Anexos

## Anexo A. Consulta exacta, fecha y hash del grafo

- **Límites distritales:** `ox.geocode_to_gdf` con las consultas "Miraflores, Provincia de
  Lima, Lima, Peru", "San Isidro, Provincia de Lima, Lima, Peru", "Surquillo, Provincia de
  Lima, Lima, Peru" y "Barranco, Provincia de Lima, Lima, Peru".
- **Red vial:** `ox.graph_from_polygon(union_de_los_4_poligonos, network_type="drive",
  simplify=True)` (con `retain_all=False`, valor por defecto). Para medir la simplificación,
  la misma llamada con `simplify=False`, sobre la misma respuesta de Overpass en caché.
- **Puntos de interés:** `ox.features_from_polygon(union_de_los_4_poligonos,
  tags={"amenity": ["hospital", "clinic", "school", "university"], "shop": ["mall",
  "supermarket"]})`.
- **Fecha de los datos de OSM** (`timestamp_osm_base` de Overpass): 2026-11-29T18:38:47Z
  <!-- CIFRA: datos.fecha_osm = 2026-11-29T18:38:47Z -->.
- **Hash SHA-256 del grafo utilizado** (`data/lima4_drive.graphml`):
  `2dfc2a0c1b370898b0754cfd6960fc7466e7e3fd02d7910962010ac280c54874`
  <!-- CIFRA: datos.hash_grafo = 2dfc2a0c1b370898b0754cfd6960fc7466e7e3fd02d7910962010ac280c54874 -->.
  Los hashes de los cuatro archivos descargados están en `data/MANIFEST.sha256`; la consulta,
  la fecha y las versiones, en `data/metadata_descarga.json`.

## Anexo B. Entorno y reproducibilidad

- **Versiones:** OSMnx 2.1.1 <!-- CIFRA: version.osmnx = 2.1.1 -->, NetworkX 3.7
  <!-- CIFRA: version.networkx = 3.7 -->, GeoPandas 1.2.0 <!-- CIFRA: version.geopandas = 1.2.0 -->,
  Shapely 2.2.0 <!-- CIFRA: version.shapely = 2.2.0 -->, NumPy 2.5.5 <!-- CIFRA: version.numpy = 2.5.5 -->,
  pandas 3.1.1 <!-- CIFRA: version.pandas = 3.1.1 -->, Matplotlib 3.11.2
  <!-- CIFRA: version.matplotlib = 3.11.2 --> y Rtree 1.4.1 <!-- CIFRA: version.rtree = 1.4.1 -->.
  Las dependencias directas, con versión exacta, están en `requirements.txt`, y el árbol
  completo, en `requirements-lock.txt`; se instalan con uv.
- **Datos congelados:** las respuestas de Overpass usadas están versionadas en `data/cache/`,
  así que `01` se vuelve a ejecutar sin red y con los mismos datos.
- **Ejecución:** `python scripts/ejecutar_todo.py --desde 02` reproduce todo el análisis desde
  los datos guardados, sin consultar OSM; `python scripts/ejecutar_todo.py` incluye la
  descarga. `python scripts/check_cifras.py` comprueba que cada cifra de este artículo coincida
  con la que calculó el código (`reports/cifras.json`).
- **Semilla:** `seed = 42` en todo muestreo aleatorio (orígenes de la eficiencia, modelo nulo,
  orden de los cortes aleatorios).

## Anexo C. Código fuente, tablas extendidas y decisiones

| Archivo | Contenido |
|---|---|
| `notebooks/01`–`05` y `07`–`09` (ocho notebooks, de `01_descarga_osm` a `09_cartografia`) | Pipeline completo, con sus salidas |
| `src/redes.py` | Eficiencia global y relativa, circuity de rutas, diámetro y componentes |
| `reports/tabla_distritos.csv` | Métricas globales por distrito (Tabla 1) |
| `reports/top5_nodos.csv`, `reports/top5_aristas.csv` | Ranking completo de intersecciones y segmentos críticos |
| `reports/modelo_nulo.csv` | Comparación con los modelos nulos (Tabla 3) |
| `reports/curvas_cortes.csv`, `reports/resiliencia_distritos.csv` | Curvas de degradación y resiliencia por distrito (Figura 2, Tabla 4) |
| `reports/puentes.csv` | Puentes del grafo y nodos que aísla cada uno |
| `docs/decisiones.md` | Decisiones metodológicas D1–D12, con alternativas y justificación |

## Anexo D. Uso de herramientas de IA

El código y la redacción se desarrollaron con asistencia de Claude Code (Anthropic) como
implementador. Cada bloque de trabajo fue revisado por un segundo agente (Antigravity, de
Google) como juez, cuyos veredictos están en `docs/agentes/revisiones/`. Las decisiones
metodológicas, la verificación de resultados y la defensa del trabajo son responsabilidad del
equipo.
