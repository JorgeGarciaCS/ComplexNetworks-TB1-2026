# Centralidad y corredores críticos de la red vial: Miraflores, San Isidro, Surquillo y Barranco

Trabajo Final de **Complex Networks** (1ACC0202), UPC 2026-2. Tema 2 del enunciado
(`docs/enunciado/enunciado.md`): identificar las intersecciones y los segmentos que concentran
el **flujo potencial** de la red vial vehicular mediante centralidad de intermediación, y
contrastarlos con las vías arteriales de OpenStreetMap.

**Equipo:** Dayana Kety Gómez Rodriguez, José Javier Villanueva Aramburú y Jorge Rolando Garcia Roca.

**Entregables:** artículo científico en [`docs/articulo/articulo.pdf`](docs/articulo/articulo.pdf)
(fuente en `docs/articulo/00`–`08`), mapas en `docs/img/` y video de la exposición (enlace en
T12).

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
- **Corredores críticos:** el 80.7 % <!-- CIFRA: top.pct_arterial_aristas = 80.7 --> de los
  segmentos con mayor betweenness son vías arteriales de OSM, frente al 27.1 %
  <!-- CIFRA: top.pct_arterial_base_aristas = 27.1 --> de la red.
- **Resiliencia:** retirar el 10.7 % <!-- CIFRA: cortes.f_mitad.dirigido = 10.7 --> de los
  segmentos de mayor betweenness reduce la eficiencia global a la mitad; al azar, hace falta
  el 15.3 % <!-- CIFRA: cortes.f_mitad.aleatorio.media = 15.3 -->.

## Instalación

Requiere Python 3.13 y [uv](https://docs.astral.sh/uv/).

```
uv venv --python 3.13 .venv
uv pip install -r requirements.txt          # dependencias directas, versiones exactas
```

Para reproducir el entorno exacto, con todas las dependencias transitivas, usa
`uv pip install -r requirements-lock.txt`.

**`rtree`.** El enunciado lo marca como requisito de sistema (`python3-rtree`). Con pip/uv, la
rueda de `rtree` ya incluye la biblioteca `libspatialindex` en Windows, macOS y Linux
x86-64/ARM64. Solo si pip tuviera que compilar `rtree` desde el código fuente, instala antes el
paquete del sistema (`sudo apt install python3-rtree` o `libspatialindex-dev` en
Debian/Ubuntu).

## Ejecución

En Windows el intérprete es `.venv\Scripts\python.exe`; en Linux y macOS, `.venv/bin/python`.

```
python scripts/ejecutar_todo.py --desde 02   # análisis completo desde los datos guardados, sin red
python scripts/ejecutar_todo.py              # desde 01: repite la descarga usando data/cache/
```

- **`--desde 02`** es la forma de **reproducir los resultados**: parte del grafo, los polígonos
  y los POI guardados en `data/` y no consulta OSM. Deja `reports/cifras.json` y
  `data/MANIFEST.sha256` idénticos.
- **Desde `01`**, OSMnx reutiliza las respuestas de Overpass versionadas en `data/cache/`, así
  que tampoco necesita red y obtiene los mismos datos: todas las cifras salen iguales salvo
  `datos.hash_grafo`. `01` vuelve a escribir `data/lima4_drive.graphml` (con otra fecha de
  creación interna), así que su hash cambia y `check_cifras.py` marca el hash del Anexo A del
  artículo. Es esperado: para volver al grafo citado, `git restore data/ reports/ notebooks/`.
- **Descarga nueva:** vacía antes `data/cache/`. OSM cambia con el tiempo, así que una descarga
  nueva puede dar otras cifras: hay que volver a ejecutar todo y actualizar el texto que no
  pase `check_cifras.py`.

Tarda unos 15 minutos; casi todo es la betweenness exacta de `05`.

## Verificación

```
python scripts/check_cifras.py               # cada cifra del texto coincide con reports/cifras.json
python scripts/verificar_sin_ejecutar.py     # notebooks ejecutados en orden y sin errores; hashes de data/
python scripts/exportar_articulo.py          # regenera docs/articulo/articulo.html y .pdf
```

## Estructura

| Carpeta | Contenido |
|---|---|
| `notebooks/` | Pipeline `01`–`05` y `07`–`09`: descarga, limpieza, POI, métricas, centralidades, modelo nulo, cortes y mapas |
| `src/` | Configuración común (`config.py`), registro de cifras (`cifras.py`) y funciones de red (`redes.py`) |
| `scripts/` | Ejecución del pipeline, verificaciones y exportación del artículo |
| `data/` | Grafo, polígonos y POI descargados, caché de Overpass, metadatos y `MANIFEST.sha256` |
| `reports/` | `cifras.json` (registro único de cifras) y tablas del análisis (`*.csv`) |
| `docs/` | Enunciado, artículo, decisiones metodológicas (`decisiones.md`), mapas y figuras (`img/`) y revisiones (`agentes/`) |

**Reproducibilidad.** Semilla fija (`seed = 42`), versiones exactas en `requirements.txt`, datos
descargados y caché de Overpass versionados, hash SHA-256 de los datos en
`data/MANIFEST.sha256` y metadatos de la descarga (fecha, consultas, versiones) en
`data/metadata_descarga.json`.

## Proceso de trabajo y uso de IA

El código y la redacción se desarrollaron con Claude Code como implementador; cada bloque fue
revisado por Antigravity (Gemini) como juez, sin poder aprobarse a sí mismo. Las reglas están en
`AGENTS.md`, las tareas en `docs/agentes/tareas.md` y los veredictos en
`docs/agentes/revisiones/`.

## Datos

Datos © [OpenStreetMap](https://www.openstreetmap.org/copyright) y sus contribuyentes,
bajo licencia ODbL. La fecha de los datos, las consultas exactas y las versiones están en
`data/metadata_descarga.json`.
