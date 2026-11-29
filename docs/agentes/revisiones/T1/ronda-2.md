# Veredicto: T1 · Ronda 2
- Juez: Antigravity (Gemini) · Rama: `feature/T1-area-ampliada` @ `47c1d2b` · Fecha: 2026-11-29
- Pedido por: Jose Villanueva
- Decisión: APROBADO
- Uso de IA: Revisión de Ronda 2 por Antigravity (Gemini) sin ejecución de notebooks, verificando el cierre del BLOQUEANTE de la Ronda 1 (`H1`) mediante `scripts/verificar_sin_ejecutar.py`, `scripts/check_cifras.py`, el diff de `b19cb21` y el contraste manual de `reports/cifras.json` con las salidas commiteadas.

## Verificación
```text
.venv\Scripts\python.exe scripts/verificar_sin_ejecutar.py
01_descarga_osm.ipynb: 5 celdas de código ejecutadas
02_limpieza_y_proyeccion.ipynb: 5 celdas de código ejecutadas
03_capas_poi.ipynb: 4 celdas de código ejecutadas
04_eda_metricas_globales.ipynb: 4 celdas de código ejecutadas
05_centralidades_corredores.ipynb: 5 celdas de código ejecutadas
06_cartografia.ipynb: 4 celdas de código ejecutadas
MANIFEST: data/lima4_drive.graphml OK
MANIFEST: data/lima4_drive.gpkg OK
MANIFEST: data/lima4_distritos.gpkg OK
MANIFEST: data/lima4_pois.gpkg OK
OK

.venv\Scripts\python.exe scripts/check_cifras.py
0 claves citadas, 17 registradas, 0 errores

# Contraste manual reports/cifras.json vs salidas commiteadas (01, 02, 04) y data/*.graphml:
17/17 claves coinciden exactamente:
- red.nodos_sin_simplificar = 16926, red.aristas_sin_simplificar = 23012 (01 celda 3)
- red.nodos = 3973, red.aristas = 8053 (01 celda 3, 04 celda 3; suma de distritos = 3973 y 8053)
- area.km2 = 26.52 (04 celda 2); por distrito (02 celda 3): miraflores 9.45 / 1373 / 2744,
  san_isidro 9.69 / 1353 / 2699, surquillo 4.58 / 846 / 1869, barranco 2.81 / 401 / 741
- 04 celda 4: 65 SCCs, componente gigante 3884 (97.8 %); 03: 317 nodos con POI de 349;
  05: 199 nodos críticos (umbral 0.0405); 06: 3 mapas regenerados en EPSG:32718 con escala, norte y leyenda
```

## Rúbrica en juego
| Criterio | Peso | Comentario |
|---|---|---|
| Construcción y calidad del dato | 15 % | Cubierto para T1: red conjunta continua de los 4 distritos con `simplify=True` (3 973 nodos, 8 053 aristas), medición previa con `simplify=False` (16 926 nodos, 23 012 aristas) sobre caché compartida, respaldo offline completo en `data/`, proyección `EPSG:32718` y atributo `distrito` en todos los nodos. |
| Rigor en el análisis de red | 30 % | Corregido el sesgo de borde de la Ronda 1: se eliminaron los 91 nodos de geometría espurios, los SCCs bajaron de 137 a 65 (componente gigante 97.8 %) y el orden distrital refleja el grafo oficial `simplify=True`. |
| Visualización y cartografía | 15 % | Los 3 mapas preliminares (`docs/img/mapa1`–`mapa3`) se regeneraron sobre el grafo corregido en `EPSG:32718` con límites distritales, barra de escala (`1 km`), norte (`N`) y leyenda (mapas definitivos en T9). |
| Reproducibilidad y código | 10 % | Todos los notebooks `01`–`06` commiteados con salidas consistentes, `MANIFEST.sha256` 4/4 OK, `metadata_descarga.json` con `"simplify": true`, `AGENTS.md` §7 actualizado para Windows y `.agents/` sin diff frente a `tf/hito2`. Queda la nota del implementador para T3 (fecha real de descarga vs caché) y el seguimiento de autoría Git de Jorge en Bloque A / T11. |

## Hallazgos
Sin hallazgos bloqueantes abiertos. Estado de los hallazgos de la Ronda 1:

### H1: `simplify=False` + `ox.simplify_graph` no equivale a `simplify=True` · RESUELTO
- Dónde: `notebooks/01_descarga_osm.ipynb` (§2 y §4), `docs/decisiones.md` (D1b), `docs/agentes/tareas.md` (T1), `AGENTS.md` (§2), `data/lima4_drive*.graphml`, `data/MANIFEST.sha256`, `data/metadata_descarga.json`, `reports/cifras.json`, `docs/img/mapa1`–`mapa3`.
- Evidencia: Commit `b19cb21`. `01` ahora genera `G = ox.graph_from_polygon(area_estudio, network_type=NETWORK_TYPE, simplify=True)` como grafo del análisis y usa `simplify=False` solo para medir `red.*_sin_simplificar` sobre la misma caché. `verificar_sin_ejecutar.py` y `check_cifras.py` pasan en verde, los 4 `.graphml` tienen 3 973 nodos, 8 053 aristas y 65 SCCs, y las 17 claves de `reports/cifras.json` coinciden 100 % con las salidas commiteadas.
- Corrección: Ninguna pendiente. (La nota sobre registrar la fecha original de Overpass frente a la ejecución desde caché queda anotada por el implementador para T3.)

### H2: Autoría de commits de T1 · DIFERIDO A BLOQUE A / T11 (MENOR)
- Dónde: Historial Git de `feature/T1-area-ampliada`.
- Evidencia: Aceptado en `respuesta-1.md`; no bloquea la integración de T1 y se verificará en T11 que Jorge cuente con commits bajo su identidad Git real en Datos (Bloque A: T2/T3).
- Corrección: Ninguna en esta rama.

### H3: Edición fuera de alcance en `.agents/skills/juez-tf/SKILL.md` e instrucción en PowerShell · RESUELTO (MENOR)
- Dónde: `AGENTS.md` (§7) y `.agents/skills/juez-tf/SKILL.md`.
- Evidencia: Commit `b19cb21` documenta `.venv\Scripts\python.exe` en `AGENTS.md` §7 y tras `5d2f871`/`47c1d2b` `git diff tf/hito2...HEAD -- .agents/` es vacío.
- Corrección: Ninguna pendiente.

## Cómo explicarlo en la exposición
Para superar con margen el mínimo de 3 000 nodos y 6 000 aristas sin cortar las vías que cruzan fronteras distritales, descargamos una sola red vehicular continua (`network_type='drive'`) sobre la unión de Miraflores, San Isidro, Surquillo y Barranco con `simplify=True` —que simplifica con un buffer de 500 m antes de recortar al polígono— y medimos también la red con `simplify=False` sobre la misma respuesta en caché para cuantificar los nodos de geometría eliminados. El respaldo crudo (grafo, polígonos distritales y 349 POI atractores) queda congelado en `data/` con metadatos y hash SHA-256, permitiendo que los notebooks `02` a `06` corran sin conexión en proyección métrica `EPSG:32718` con el distrito de cada nodo asignado por join espacial.
