# Respuesta: B · Ronda 1

Decisión del juez: APROBADO CON MENORES, sin ronda 2.

| Hallazgo | Decisión | Evidencia / commit |
|---|---|---|
| H1 | ACEPTO | `5ea8f5a`. `02` §5 y D6 explican que los únicos `maxspeed` no numéricos eran los `busway` (excluidos por D12), que el parser queda como garantía y que `pct.sin_maxspeed` y `pct.speed_imputada` difieren porque se miden sobre el grafo descargado y sobre el de análisis. |
| H2 | ACEPTO | `5ea8f5a`. `top5_nodos.csv` agrega `tipos` (tipos `highway` incidentes) y `top5_aristas.csv` agrega `poi_extremos` (suma de `poi_count` de `u` y `v`). Se volvió a ejecutar desde `05`: `reports/cifras.json` no cambió (200 claves) y los `.graphml` y mapas salieron idénticos. |
| H3 | ACEPTO | `5ea8f5a`. D3 incluye la fórmula de eficiencia global sobre el `MultiDiGraph` (mínima `length` entre paralelas, par sin ruta = 0, $E/E_{ideal}$); `04` distingue la circuity de arista (`ox.basic_stats`) de la circuity de rutas de `07`. |
| H4 | ACEPTO (diferido) | Requiere commits de Dayana con su identidad de git real (bloque C o T11). El implementador no puede corregirlo. |

Verificación: `verificar_sin_ejecutar.py` → OK; `check_cifras.py` → 9 claves citadas, 200
registradas, 0 errores.
