# Veredicto: T1 · Ronda 1
- Juez: Antigravity (Gemini) · Rama: `feature/T1-area-ampliada` @ `f90bc75` · Fecha: 2026-11-29
- Ejecutado por: Jose Villanueva
- Decisión: CAMBIOS
- Uso de IA: Revisión automatizada por Antigravity (Gemini) sobre el diff `tf/hito2...feature/T1-area-ampliada`, los artefactos en `data/`, `reports/cifras.json`, los 3 mapas y la corrida `--desde 02` provista por Jose Villanueva.

## Verificación
```text
# Corrida manual de respaldo offline (--desde 02; no se re-ejecutó 01 contra Overpass en vivo):
.venv\Scripts\python.exe scripts\ejecutar_todo.py --desde 02
-> 02_limpieza_y_proyeccion.ipynb ... OK en 4 s
-> 03_capas_poi.ipynb ... OK en 4 s
-> 04_eda_metricas_globales.ipynb ... OK en 8 s
-> 05_centralidades_corredores.ipynb ... OK en 99 s
-> 06_cartografia.ipynb ... OK en 5 s
data/MANIFEST.sha256: 4 archivos
Todo OK: 5 notebooks
(Diff tras la corrida: 0 cambios en data/, reports/cifras.json, docs/img/ ni salidas de celdas; 0 palabras de red en 02–06.)

# Anclas y hashes:
.venv\Scripts\python.exe scripts/check_cifras.py
0 claves citadas, 17 registradas, 0 errores
.venv\Scripts\python.exe scripts/check_cifras.py --autoprueba
autoprueba OK: detecta valores distintos y claves inexistentes
MANIFEST.sha256: lima4_drive.graphml OK · lima4_drive.gpkg OK · lima4_distritos.gpkg OK · lima4_pois.gpkg OK

# Verificación offline contra data/cache (sin nuevas descargas):
simplify=True:            3973 nodes, 8053 edges | SCCs: 65 (57 de tamaño 1, gigante: 3884 = 97.76 %)
simplify=False + post:    4015 nodes, 8082 edges | SCCs: 137 (130 de tamaño 1, gigante: 3859 = 96.11 %)
Only in saved (91 nodes):         degree={1: 75, 2: 16}, street_count={2: 91}
Only in simplify=True (49 nodes): degree={2: 27, 4: 12, 3: 4, 1: 3, 6: 3}, street_count={3: 44, 4: 5}
```

## Rúbrica en juego
| Criterio | Peso | Comentario |
|---|---|---|
| Construcción y calidad del dato | 15 % | Cubre bien la unión continua de los 4 distritos (162 aristas interdistritales, polígono único sin huecos), el respaldo offline (`lima4_distritos.gpkg`, 349 POI válidos en `lima4_pois.gpkg`, `.graphml`/`.gpkg`), la proyección a `EPSG:32718` y el join espacial de `distrito` (0 nulos). **Falta corregir H1:** el grafo guardado retiene 91 nodos de geometría y pierde 49 intersecciones reales del perímetro frente a `simplify=True`. |
| Rigor en el análisis de red | 30 % | Afectado aguas abajo por **H1**: los SCCs se duplican con creces (137 vs 65) y se invierte el conteo de nodos entre Miraflores y San Isidro (`1 367` vs `1 390` en el grafo guardado frente a `1 373` vs `1 353` con `simplify=True`), lo que sesgaría T3–T8. |
| Visualización y cartografía | 15 % | Los 3 mapas preliminares (`docs/img/mapa1`–`mapa3`) se regeneraron en `EPSG:32718` sobre los 4 distritos con límites distritales, barra de escala (`1 km`), norte (`N`) y leyenda (mapas definitivos en T9). |
| Reproducibilidad y código | 10 % | Excelente base: `src/config.py` centralizado, `02`–`06` 100 % offline y deterministas, `data/metadata_descarga.json` con fecha/consultas/versiones, `RANDOM_SEED = 42`, `.gitattributes` y `data/MANIFEST.sha256` limitado a los 4 crudos de `01`. Cuidar autoría Git (H2) y separación de archivos `.agents/` (H3). |

### Lista rápida de T1 y `AGENTS.md` §3
- **Cumplen:** respaldo offline de distritos y POI (`01`), `assert` de tamaño (`≥ 3 000` nodos, `≥ 6 000` aristas, `≤ 60 000` nodos), `distrito` por join espacial en `EPSG:32718` (`02`, conservado hasta `05`), `02`–`06` sin consultas a OSM, registro de `red.nodos`, `red.aristas` y `area.km2` total y por distrito en `reports/cifras.json`, confirmación de D1, `check_cifras.py` en verde sin cifras a mano en documentos vigilados, sin afirmaciones sobre tráfico real (§3.9), mapas con escala/norte/leyenda (§3.10) y `MANIFEST.sha256` (§3.11).
- **No cumple:** `AGENTS.md` §3.3 / enunciado (`simplify=True`) y exactitud de D1b (**H1 BLOQUEANTE**).

## Hallazgos
### H1: `simplify=False` + `ox.simplify_graph` no equivale a `simplify=True` y deja 91 nodos de geometría y 73 SCC espurios · BLOQUEANTE
- Dónde: `notebooks/01_descarga_osm.ipynb` (celdas de §2 y §4), `docs/decisiones.md` (D1b), `data/lima4_drive.graphml`, `reports/cifras.json` (y el criterio 1 de T1 en `docs/agentes/tareas.md`).
- Evidencia:
  - `docs/enunciado/enunciado.md` (línea 135) y `AGENTS.md` §3.3 exigen *"usar `simplify=True` y explicar el efecto de la simplificación sobre el conteo de nodos"*.
  - `01_descarga_osm.ipynb` (§2) y `docs/decisiones.md` (D1b) afirman que `ox.graph_from_polygon(..., simplify=False)` + `ox.simplify_graph(G_crudo)` da *"el mismo resultado que `simplify=True`"*.
  - En `osmnx==2.1.1`, `ox.graph.graph_from_polygon` descarga un grafo con buffer de 500 m (`G_buff`), simplifica **antes** de recortar al polígono cuando `simplify=True` y luego recorta al polígono. Al pasar `simplify=False`, recorta primero al polígono y luego `ox.simplify_graph` no puede eliminar los nodos de geometría del borde que quedaron de grado 1, a la vez que colapsa intersecciones reales del perímetro cuyo ramal exterior fue recortado.
  - Ejecutando ambos sobre el mismo caché local (`data/cache`, 0 archivos nuevos creados, sin red): `simplify=True` produce **3 973 nodos, 8 053 aristas y 65 SCCs** (57 de tamaño 1; gigante 3 884 = 97.76 %; Miraflores 1 373, San Isidro 1 353, Surquillo 846, Barranco 401), mientras que el grafo guardado tiene **4 015 nodos, 8 082 aristas y 137 SCCs** (130 de tamaño 1; gigante 3 859 = 96.11 %; San Isidro 1 390, Miraflores 1 367, Surquillo 847, Barranco 411). El grafo actual conserva **91 nodos de geometría espurios** (todos con `street_count == 2` en `G_buff`: 75 con grado 1 y 16 con grado 2), pierde **49 intersecciones reales del borde** (44 con `street_count == 3` y 5 con `street_count == 4`) y altera `street_count` en 18 nodos comunes.
- Corrección: En `01_descarga_osm.ipynb`, usar `G_crudo = ox.graph_from_polygon(area_estudio, network_type=NETWORK_TYPE, simplify=False)` únicamente para registrar `red.nodos_sin_simplificar` y `red.aristas_sin_simplificar`, y obtener el grafo a guardar con `G = ox.graph_from_polygon(area_estudio, network_type=NETWORK_TYPE, simplify=True)` (reutiliza exactamente el mismo caché de Overpass en `data/cache` sin consultas adicionales y sigue pasando el `assert` con 3 973 nodos y 8 053 aristas). Actualizar `metadata_descarga.json` (`"simplify": true`), corregir D1b en `docs/decisiones.md` (explicando que ambos llamados comparten caché de Overpass para conservar el buffer-antes-del-recorte de `simplify=True`), alinear la redacción del criterio 1 de T1 en `docs/agentes/tareas.md` y de `AGENTS.md` §2 con el enunciado, y volver a ejecutar el pipeline para regenerar `data/`, `data/MANIFEST.sha256`, `reports/cifras.json` y `docs/img/`.

### H2: Autoría de commits de T1 no corresponde a quien defiende Datos · MENOR
- Dónde: Commits `2c3d312` y `f90bc75` en `feature/T1-area-ampliada`.
- Evidencia: `AGENTS.md` §1 y `docs/agentes/tareas.md` asignan T1 (*Datos*) a **Jorge**, y `AGENTS.md` §4 indica: *"Los 3 integrantes deben tener commits propios con su identidad de git real: cada uno commitea la parte que defiende."* Ambos commits figuran con autor `Jose Villanueva <jjvillanueva.aramburu@gmail.com>`.
- Corrección: Asegurar que Jorge registre commits propios con su identidad Git real en la parte de Datos (en la corrección de T1 o en T2/T3) antes de la verificación final en T11.

### H3: Edición fuera de alcance en `.agents/skills/juez-tf/SKILL.md` e instrucción de activación en PowerShell · MENOR
- Dónde: `.agents/skills/juez-tf/SKILL.md` (líneas 20–22) y `AGENTS.md` (§7, línea 130).
- Evidencia: La tarea de datos `T1` modificó la skill del rol juez (`.agents/skills/juez-tf/SKILL.md`), lo que conviene mantener separado de ramas funcionales (`AGENTS.md` §5). Además, en PowerShell de Windows con `ExecutionPolicy` restringida por defecto, `.venv\Scripts\activate` falla por `UnauthorizedAccess`, mientras que `.venv\Scripts\python.exe` ejecuta directamente con el entorno de `uv`.
- Corrección: Evitar tocar `.agents/` desde tareas de contenido/datos y documentar `.venv\Scripts\python.exe` como alternativa directa en Windows PowerShell.

## Cómo explicarlo en la exposición
Para cumplir el mínimo de 3 000 nodos y 6 000 aristas sin cortar las vías que cruzan fronteras distritales, descargamos una sola red vehicular continua (`network_type='drive'`) sobre la unión de Miraflores, San Isidro, Surquillo y Barranco usando `simplify=True`, y medimos también la red sin simplificar sobre la misma respuesta de Overpass para cuantificar cuántos nodos de geometría elimina OSMnx. Todo el respaldo crudo (grafo, polígonos distritales y 349 POI atractores) queda congelado en `data/` con su fecha, consultas, versiones y hash SHA-256, de modo que los notebooks `02` a `06` se ejecutan 100 % sin conexión en proyección métrica `EPSG:32718`, asignando a cada intersección su distrito por join espacial.
