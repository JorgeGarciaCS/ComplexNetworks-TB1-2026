# Respuesta: A · Ronda 1

| Hallazgo | Decisión | Evidencia / commit |
|---|---|---|
| H1 | ACEPTO | `e0625cd`. Verificado en `data/lima4_drive_proj.graphml`: 35 aristas `busway` con `maxspeed='none'`, que OSMnx no puede leer como número. `02` clasifica ahora la velocidad observada con el mismo parser que usa `ox.add_edge_speeds` (`ox.routing._clean_maxspeed`; en las listas basta un valor legible, como en `_collapse_multiple_maxspeed_values`). Resultado en `02` §5: `pct.speed_imputada` = 24.3 (antes 23.9) y la fila `busway` muestra 0.0 % con velocidad observada. El texto de `02` §3 y §5 distingue *etiqueta ausente* (`pct.sin_*`, grafo descargado) de *velocidad imputada* (`pct.speed_imputada`, grafo de análisis). Es la única clave de `reports/cifras.json` que cambia. |
| H1 (extra) | ACEPTO | `e0625cd`. Al volver a ejecutar `01` apareció una variación no reportada: 4 aristas con `highway=['residential', 'living_street']` cambian de orden entre ejecuciones (orden de iteración de un `set` en la simplificación de OSMnx). Como la imputación agrupa por el primer tipo, la velocidad de respaldo variaba (45.1 frente a 44.9 km/h). `02` ordena esas listas antes de imputar; dos ejecuciones seguidas de `02` producen el mismo `lima4_drive_proj.graphml` y el mismo `reports/cifras.json`, byte a byte. Queda en D6. |
| H2 | ACEPTO (diferido) | El implementador no puede corregirlo: requiere commits de Jorge con su identidad de git real. Sigue como criterio de T11. |
| H3 | ACEPTO | `dfd84e1`. `01` §4 y `README.md` indican vaciar `data/cache/` antes de una descarga nueva, y `01` se detiene (`assert`) si las marcas `timestamp_osm_base` de la caché están separadas por más de un día, es decir, si mezclan descargas distintas. |

Verificación tras las correcciones (pipeline completo desde `01` y luego desde `02`):
`verificar_sin_ejecutar.py` → OK; `check_cifras.py` → 9 claves citadas, 49 registradas, 0
errores.
