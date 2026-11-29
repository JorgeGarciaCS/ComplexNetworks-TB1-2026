# Respuesta: T1 · Ronda 1

| Hallazgo | Decisión | Evidencia / commit |
|---|---|---|
| H1 | ACEPTO | `b19cb21`. Verificado en el código de `ox.graph.graph_from_polygon` (osmnx 2.1.1): con `simplify=True` simplifica `G_buff` (buffer de 500 m) y recién después recorta al polígono. `01` guarda ahora el grafo de `simplify=True`; `simplify=False` solo registra `red.*_sin_simplificar`, sobre la misma caché. Tras volver a correr desde `01`, `reports/cifras.json` y `04` dan exactamente los valores del veredicto: `red.nodos` 3973, `red.aristas` 8053, 65 SCC, componente gigante 97.8 %, y por distrito Miraflores 1373, San Isidro 1353, Surquillo 846 y Barranco 401. Se corrigieron D1b, el criterio 1 de T1 y AGENTS §2. |
| H2 | ACEPTO (diferido) | No lo puede corregir el implementador: requiere que Jorge commitee con su identidad de git real. Queda como criterio de T11 (verificación de autoría). |
| H3 | ACEPTO | `b19cb21`: AGENTS §7 documenta `.venv\Scripts\python.exe` en Windows. El mismo ajuste en `.agents/skills/juez-tf/SKILL.md` no se hace en esta rama: irá en un commit de proceso aparte sobre `tf/hito2`, como pide el hallazgo. |

**Nota para T3:** como `01` se volvió a ejecutar desde la caché de `data/cache`,
`metadata_descarga.json` registra la fecha de esta ejecución y no la de la respuesta de
Overpass (el mismo día, una hora antes). T3 debe registrar la fecha real de la descarga.
