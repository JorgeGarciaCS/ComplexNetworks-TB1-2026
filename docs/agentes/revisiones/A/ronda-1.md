# Veredicto: A · Ronda 1
- Juez: Antigravity (Gemini) · Rama: `feature/A-datos` @ `199f0c7` · Fecha: 2026-11-29
- Pedido por: Jose Villanueva
- Decisión: CAMBIOS
- Uso de IA: Revisión sin ejecución de notebooks por Antigravity (Gemini) sobre el diff `tf/hito2...feature/A-datos` (T2 y T3), las salidas commiteadas de `01`–`06`, `reports/cifras.json`, `README.md`, `docs/hito1_informe.md`, `docs/decisiones.md`, los artefactos de `data/` y los 3 mapas de `docs/img/`.

## Verificación
```text
.venv\Scripts\python.exe scripts/verificar_sin_ejecutar.py
01_descarga_osm.ipynb: 5 celdas de código ejecutadas
02_limpieza_y_proyeccion.ipynb: 7 celdas de código ejecutadas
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
9 claves citadas, 49 registradas, 0 errores

.venv\Scripts\python.exe scripts/check_cifras.py --autoprueba
autoprueba OK: detecta valores distintos y claves inexistentes

# Inspección de data/lima4_drive_proj.graphml (7 902 aristas del SCC gigante):
speed_kph: float (min=20.0, mediana=40.0, max=80.0, NaN=0)
travel_time: float (min=0.016 s, max=230.363 s, NaN=0, max |travel_time - length/(speed/3.6)| = 0.0)
Aristas con maxspeed NaN en Gp:    1886 (23.87 % -> 23.9 %)
Aristas con maxspeed=='none' en Gp:  35 (todas highway='busway', Metropolitano: 27 Barranco, 4 San Isidro, 4 Miraflores)
busway (37 aristas): 35 con maxspeed='none' y 2 con NaN -> todas tienen speed_kph = 45.10223036 (media global, igual que unclassified)
Total aristas realmente imputadas por ox.add_edge_speeds: 1921 / 7902 = 24.31 % (24.3 %, no 23.9 %)
```

## Rúbrica en juego
| Criterio | Peso | Comentario |
|---|---|---|
| Construcción y calidad del dato | 15 % | Muy buen avance en T3: % de faltantes en `maxspeed`, `lanes` y `name` total y por distrito (15 claves), cuantificación de `simplify=True` (`-76.5 %` nodos, `-65.0 %` aristas), POIs proyectados a `EPSG:32718` antes del centroide sin `UserWarning` (349 POI en 3 categorías, 317 nodos atractores), restricción documentada al SCC gigante (D10: 3 884 nodos = `97.8 %`, 7 902 aristas, sigue cumpliendo ≥ 3 000 / ≥ 6 000), imputación de velocidades basada en datos (`ox.add_edge_speeds`, D6) y `travel_time` numérico válido en el 100 % de las aristas. **Falta corregir H1** (cifra `pct.speed_imputada` y fila `busway` en `02` celda 6). |
| Reproducibilidad y código | 10 % | T2 muy bien ejecutado: `README.md` con 9 cifras reales ancladas y 0 cifras a mano, `docs/hito1_informe.md` marcado claramente como histórico/superado con copias preservadas de los mapas en `docs/img/hito1/`, `check_cifras.py` y `verificar_sin_ejecutar.py` en verde, `metadata_descarga.json` con `fecha_datos_osm_utc` tomada de `osm3s.timestamp_osm_base` de Overpass, y `MANIFEST.sha256` sobre los 4 crudos de `01`. Cuidar autoría Git de Jorge (H2) y limpieza de `data/cache/` (H3). |
| Visualización y cartografía | 15 % | Los 3 mapas preliminares (`docs/img/mapa1`–`mapa3`) se regeneraron sobre el SCC gigante en `EPSG:32718` con límites distritales, escala (`1 km`), norte (`N`) y leyenda (definitivos en T9). |
| Interpretación y explicabilidad | 20 % | `README.md` distingue explícitamente **flujo potencial** frente a tráfico real (`AGENTS.md` §3.9), y D6/D10 quedan documentadas de forma clara en `docs/decisiones.md`. |

### Revisión de T2, T3, cifras y `AGENTS.md` §3
- **T2 (Cifras ancladas e informe del Hito 1):** Cumple los 3 criterios. Todas las cifras visibles de resultado en `README.md` (9/9) llevan su ancla `<!-- CIFRA: ... -->` y coinciden con `reports/cifras.json`; `docs/articulo/00`–`08` solo tienen encabezados de plantilla sin cifras a mano; `docs/hito1_informe.md` queda marcado como histórico y señala explícitamente el error de `~2500 nodos`.
- **T3 (Calidad de datos, POIs y trazabilidad):** Cumplen 6 de 7 criterios y `speed_kph`/`travel_time` están bien calculados en el grafo, pero el registro `pct.speed_imputada` y la tabla de `02` celda 6 contienen una cifra incorrecta (**H1 BLOQUEANTE**).
- **Contraste manual de `reports/cifras.json` (49 claves):** 48/49 claves coinciden exactamente con las salidas commiteadas de `01`–`04` y con la aritmética de los grafos en `data/`; la excepción es `pct.speed_imputada` (coincide con el `print` de `02` celda 6, pero ese cálculo omite 35 aristas imputadas con `maxspeed='none'`, **H1**).
- **`AGENTS.md` §3:** Cumplen §3.1–§3.3, §3.5–§3.7, §3.9–§3.11; **§3.4 / §3.8** afectados puntualmente por **H1** (`pct.speed_imputada` incorrecta en `reports/cifras.json`).

## Hallazgos
### H1: `02` celda 6 no cuenta `maxspeed='none'` como velocidad imputada (`pct.speed_imputada` incorrecto y `busway` reportado en 94.6 %) · BLOQUEANTE
- Dónde: `notebooks/02_limpieza_y_proyeccion.ipynb` (celda 6, líneas 670 y 677), `reports/cifras.json` (`"pct.speed_imputada": 23.9`).
- Evidencia:
  - En `data/lima4_drive_proj.graphml` (7 902 aristas del SCC gigante), 1 886 aristas tienen `maxspeed` ausente (`NaN`, `23.87 %`) y **35 aristas adicionales** —todas `highway='busway'` (corredor del Metropolitano: 27 en Barranco, 4 en San Isidro y 4 en Miraflores)— tienen la cadena literal `maxspeed='none'`.
  - `ox.add_edge_speeds(G_proj)` no puede interpretar `'none'` como velocidad numérica y, correctamente, imputa las **37/37 aristas `busway`** (las 35 con `'none'` y las 2 con `NaN`) con la media global de respaldo (`45.10223036 km/h`, exactamente el mismo valor que reciben las 4 aristas `unclassified` con `0.0 %` de velocidades observadas). El grafo guardado tiene `speed_kph` y `travel_time` correctos.
  - Sin embargo, `02` celda 6 define `aristas["con_maxspeed"] = ~falta(aristas["maxspeed"])`, que solo verifica `pd.isna(v)` y trata `'none'` como dato numérico presente. Como consecuencia:
    1. `reports/cifras.json` registra `"pct.speed_imputada": 23.9` (`1 886 / 7 902`), cuando la fracción real de aristas cuya velocidad fue imputada por `ox.add_edge_speeds` es **`24.3 %`** (`1 921 / 7 902`); y
    2. la tabla impresa en `02` celda 6 muestra `busway | 37 | pct_con_maxspeed = 94.6 | speed_kph_media = 45.1`, afirmando que el 94.6 % de las aristas `busway` tenían velocidad observada cuando en realidad **0.0 %** tenían velocidad numérica parseable.
- Corrección: En `02` celda 6, clasificar como velocidad observada solo las aristas con `maxspeed` numérico parseable por `ox.add_edge_speeds` (excluyendo etiquetas no numéricas como `'none'`), de modo que `pct.speed_imputada` en `reports/cifras.json` registre **`24.3`** (`1 921 / 7 902`) y la fila `busway` de la tabla muestre `0.0 %`. Aclarar brevemente en el texto de `02` §3/§5 la diferencia entre etiqueta `maxspeed` ausente (`pct.sin_maxspeed` = `24.1 %` sobre las 8 053 aristas descargadas) y velocidad imputada (`pct.speed_imputada` = `24.3 %` sobre las 7 902 aristas del SCC, que incluye los 35 segmentos `busway` etiquetados con `maxspeed='none'`). Re-ejecutar `02` (los valores de `speed_kph` y `travel_time` en `data/lima4_drive_proj.graphml` no cambian) y volver a verificar con `verificar_sin_ejecutar.py` y `check_cifras.py`.

### H2: Autoría Git del bloque de Datos (T1, T2 y T3) aún sin commits de Jorge · MENOR
- Dónde: Historial Git de `feature/A-datos` (`f8f5897`, `199f0c7`).
- Evidencia: `AGENTS.md` §1 y `docs/agentes/tareas.md` asignan T1, T2 y T3 (*Datos*) a **Jorge**, y `AGENTS.md` §4 exige commits propios con identidad Git real de cada integrante en la parte que defiende. Ambos commits del Bloque A figuran bajo `Jose Villanueva <jjvillanueva.aramburu@gmail.com>`.
- Corrección: Coordinar que Jorge realice commits con su identidad Git real en la parte de Datos (en la corrección de H1 de este bloque y/o en T11 y su parte del artículo/guion) para cumplir `AGENTS.md` §4 y el criterio de cierre de T11.

### H3: Lectura de `timestamp_osm_base` recorre todos los `.json` de `data/cache/` · MENOR
- Dónde: `notebooks/01_descarga_osm.ipynb` (celda 5, líneas 287–293).
- Evidencia: `CACHE_OSM.glob("*.json")` funciona hoy porque `data/cache/` contiene exactamente las 2 respuestas de Overpass de esta descarga (`18:38:47Z` y `18:39:45Z`), pero si en corridas futuras quedaran archivos JSON de descargas anteriores, sus marcas temporales se mezclarían en `data/metadata_descarga.json`.
- Corrección: Documentar que `data/cache/` debe vaciarse antes de una descarga limpia desde Overpass (p. ej. al ejecutar la corrida completa de T11), o filtrar las respuestas de caché correspondientes a la corrida actual.

## Cómo explicarlo en la exposición
En la limpieza de datos proyectamos el grafo y los 349 POI a `EPSG:32718` antes de calcular áreas, joins o centroides, cuantificamos el efecto de `simplify=True` (elimina el 76.5 % de nodos de geometría y el 65.0 % de aristas) y reportamos los faltantes de `maxspeed`, `lanes` y `name` por distrito —donde destaca Surquillo con casi la mitad de sus tramos sin velocidad declarada—. Como el grafo es dirigido y respeta sentidos (`oneway`), restringimos el análisis al componente fuertemente conexo gigante (3 884 nodos, 97.8 % de la red) para que todo par tenga ruta de ida y vuelta, e imputamos las velocidades faltantes o no numéricas con `ox.add_edge_speeds` usando la media observada por tipo de vía para obtener `travel_time` sin perder ninguna arista.
