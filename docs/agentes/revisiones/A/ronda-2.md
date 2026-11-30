# Veredicto: A · Ronda 2
- Juez: Antigravity (Gemini) · Rama: `feature/A-datos` @ `37309c5` · Fecha: 2026-11-29
- Pedido por: Jose Villanueva
- Decisión: APROBADO
- Uso de IA: Revisión de Ronda 2 sin ejecución de notebooks por Antigravity (Gemini), verificando el cierre del BLOQUEANTE de la Ronda 1 (`H1`) y de `H3` mediante `scripts/verificar_sin_ejecutar.py`, `scripts/check_cifras.py`, el diff `b76f561...37309c5`, las salidas commiteadas de `01`–`02`, `docs/decisiones.md`, `README.md` y `reports/cifras.json`.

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

# Contraste manual tras e0625cd y dfd84e1:
- 02 celda 6: "Aristas con varios tipos de vía (lista ordenada para que la imputación sea determinista): 4"
- 02 celda 6: "Aristas con velocidad imputada: 24.3 %" -> reports/cifras.json "pct.speed_imputada": 24.3
- 02 celda 6 tabla: busway | aristas=37 | pct_con_maxspeed=0.0 | speed_kph_media=45.1
- 01 celda 5: assert fin - inicio < datetime.timedelta(days=1) sobre timestamp_osm_base (OK: 18:38:47Z, 18:39:45Z)
- 49/49 claves en reports/cifras.json coinciden con las salidas commiteadas; 9/9 anclas en README.md válidas
```

## Rúbrica en juego
| Criterio | Peso | Comentario |
|---|---|---|
| Construcción y calidad del dato | 15 % | Cubierto para Bloque A (T3): % de faltantes en `maxspeed`, `lanes` y `name` total y por distrito, cuantificación de `simplify=True`, POIs proyectados antes de centroides sin warnings (349 POI, 317 nodos), restricción documentada al SCC gigante (D10) e imputación determinista de `speed_kph` y `travel_time` con conteo exacto de velocidades imputadas (`24.3 %`, D6). |
| Reproducibilidad y código | 10 % | Cubierto para Bloque A (T2 y trazabilidad de T3): `README.md` con 9 cifras reales ancladas, `docs/hito1_informe.md` marcado como histórico con mapas preservados en `docs/img/hito1/`, orden determinista de listas `highway` en `02`, guarda contra caché mezclada en `01`, `MANIFEST.sha256` 4/4 OK y `check_cifras.py` en verde. Queda el seguimiento de autoría Git de Jorge para T11 (H2). |
| Visualización y cartografía | 15 % | Los 3 mapas preliminares (`docs/img/mapa1`–`mapa3`) permanecen actualizados sobre el SCC gigante en `EPSG:32718` con escala, norte, leyenda y límites distritales (definitivos en T9). |
| Interpretación y explicabilidad | 20 % | `README.md`, `02` y `docs/decisiones.md` (D6, D10) distinguen explícitamente flujo potencial frente a tráfico real y etiqueta ausente frente a velocidad imputada. |

## Hallazgos
Sin hallazgos bloqueantes abiertos. Estado de los hallazgos de la Ronda 1:

### H1: `02` celda 6 no contaba `maxspeed='none'` como velocidad imputada · RESUELTO
- Dónde: `notebooks/02_limpieza_y_proyeccion.ipynb` (§3 y §5 / celda 6), `docs/decisiones.md` (D6), `reports/cifras.json`.
- Evidencia: Commit `e0625cd`. `02` celda 6 ahora clasifica velocidad observada con el mismo parser que `ox.add_edge_speeds` (`ox.routing._clean_maxspeed`), actualizando `pct.speed_imputada` a **`24.3`** en `reports/cifras.json` y la fila `busway` a **`0.0 %`**; además ordena las 4 listas `highway` antes de imputar para garantizar determinismo entre ejecuciones, y documenta ambos detalles en D6 y en el texto de `02` §3/§5.
- Corrección: Ninguna pendiente.

### H2: Autoría Git de Jorge en la parte de Datos · DIFERIDO A T11 (MENOR)
- Dónde: Historial Git de `feature/A-datos`.
- Evidencia: Aceptado y diferido en `respuesta-1.md`. No bloquea la integración del Bloque A; se verificará en T11 que Jorge registre commits propios con su identidad Git real en las partes que defiende (correcciones/T11/artículo/guion).
- Corrección: Ninguna en esta rama.

### H3: Lectura de `timestamp_osm_base` en `data/cache/*.json` · RESUELTO (MENOR)
- Dónde: `notebooks/01_descarga_osm.ipynb` (§4 / celda 5) y `README.md`.
- Evidencia: Commit `dfd84e1` documenta en `01` §4 y `README.md` vaciar `data/cache/` antes de una descarga nueva, y añade en `01` celda 5 `assert fin - inicio < datetime.timedelta(days=1)` para detectar si la caché mezcla descargas separadas.
- Corrección: Ninguna pendiente.

## Cómo explicarlo en la exposición
En la limpieza de datos proyectamos el grafo y los 349 POI a `EPSG:32718` antes de calcular áreas, joins o centroides, cuantificamos el efecto de `simplify=True` (elimina el 76.5 % de los nodos de geometría y el 65.0 % de las aristas) y reportamos los faltantes de `maxspeed`, `lanes` y `name` por distrito. Restringimos la red al componente fuertemente conexo gigante (3 884 nodos, 97.8 % de la red) para garantizar conectividad dirigida en ambos sentidos, e imputamos con `ox.add_edge_speeds` todas las aristas sin velocidad numérica válida (24.3 %, incluidos los tramos `busway` del Metropolitano etiquetados como `'none'`) para calcular `travel_time` de forma determinista y sin perder aristas.
