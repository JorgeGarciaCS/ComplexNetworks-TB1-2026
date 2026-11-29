# Centralidad y corredores críticos de la red vial: Miraflores, San Isidro, Surquillo y Barranco

Trabajo Final de **Complex Networks** (1ACC0202), UPC 2026-2. Tema 2 del enunciado
(`docs/enunciado/enunciado.md`): identificar las intersecciones y los segmentos que concentran
el **flujo potencial** de la red vial vehicular mediante centralidad de intermediación, y
contrastarlos con las vías arteriales de OpenStreetMap.

**Equipo:** Dayana Gomez, Jose Villanueva y Jorge.

## La red en cifras

Todas las cifras salen de `reports/cifras.json`, que escriben los notebooks; ninguna se
escribe a mano (ver `AGENTS.md` §9).

- **Área de estudio:** 4 distritos contiguos de Lima, con 26.52 km² <!-- CIFRA: area.km2 = 26.52 -->,
  descargados como una sola red `drive` sobre la unión de sus polígonos.
- **Grafo descargado** (`simplify=True`): 3 973 nodos <!-- CIFRA: red.nodos = 3973 --> y
  8 053 aristas <!-- CIFRA: red.aristas = 8053 -->. Sin simplificar tenía 16 926 nodos
  <!-- CIFRA: red.nodos_sin_simplificar = 16926 -->: la simplificación elimina el 76.5 %
  <!-- CIFRA: pct.reduccion_nodos_simplify = 76.5 --> de los nodos, que eran puntos de
  geometría y no intersecciones.
- **Grafo de análisis** (componente fuertemente conexo gigante): 3 871 nodos
  <!-- CIFRA: red.nodos_scc = 3871 -->, el 97.4 % <!-- CIFRA: pct.nodos_en_scc = 97.4 --> de
  la red descargada.
- **Calidad del dato:** al 24.1 % <!-- CIFRA: pct.sin_maxspeed = 24.1 --> de las aristas les
  falta `maxspeed`; su velocidad se imputa con la media observada por tipo de vía.
- **Capa complementaria:** 349 puntos de interés <!-- CIFRA: red.pois = 349 --> atractores de
  viajes (salud, educación y comercio).

## Estructura

| Carpeta | Contenido |
|---|---|
| `notebooks/` | Pipeline `01`–`05` y `07`–`09`: descarga, limpieza, POI, métricas, centralidades, modelo nulo, cortes y mapas |
| `src/` | Configuración común (`config.py`) y registro de cifras (`cifras.py`) |
| `data/` | Grafo y capas descargadas, metadatos de la descarga y `MANIFEST.sha256` |
| `reports/` | `cifras.json`: el registro único de cifras |
| `docs/` | Enunciado, artículo (`articulo/`), decisiones metodológicas y mapas (`img/`) |

## Cómo ejecutarlo

Con [uv](https://docs.astral.sh/uv/):

```
uv venv --python 3.13 .venv
uv pip install -r requirements.txt
.venv\Scripts\python.exe scripts\ejecutar_todo.py --desde 02   # sin conexión, desde data/
.venv\Scripts\python.exe scripts\ejecutar_todo.py              # desde 01 (usa data/cache/ si existe)
```

Para una **descarga nueva** desde OSM, vacía antes `data/cache/`: si no, `01` reutiliza las
respuestas guardadas de Overpass y la fecha de los datos sigue siendo la anterior.

En Linux, `.venv/bin/python` en lugar de `.venv\Scripts\python.exe`. Las instrucciones
completas de instalación (incluido `rtree`) se terminan en T11.

## Datos

Datos © [OpenStreetMap](https://www.openstreetmap.org/copyright) y sus contribuyentes,
bajo licencia ODbL. La fecha de los datos, las consultas exactas y las versiones están en
`data/metadata_descarga.json`.
