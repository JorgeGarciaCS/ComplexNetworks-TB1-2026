# Veredicto: C · Ronda 1
- Juez: Antigravity (Gemini) · Rama: `feature/C-mapas-articulo` @ `e8b42b0` · Fecha: 2026-11-29
- Pedido por: Jose Villanueva
- Decisión: APROBADO CON MENORES
- Uso de IA: Revisión sin ejecución de notebooks por Antigravity (Gemini) sobre el diff `tf/hito2...feature/C-mapas-articulo` (`T9` y `T10`), `notebooks/09_cartografia.ipynb`, `scripts/exportar_articulo.py`, `scripts/ejecutar_todo.py`, los 4 mapas en `docs/img/`, las 9 secciones de `docs/articulo/00`–`08`, las 18 páginas de `docs/articulo/articulo.pdf`, `reports/cifras.json` y `data/MANIFEST.sha256`.

## Verificación
```text
.venv\Scripts\python.exe scripts/verificar_sin_ejecutar.py
01_descarga_osm.ipynb: 5 celdas de código ejecutadas
02_limpieza_y_proyeccion.ipynb: 7 celdas de código ejecutadas
03_capas_poi.ipynb: 4 celdas de código ejecutadas
04_eda_metricas_globales.ipynb: 4 celdas de código ejecutadas
05_centralidades_corredores.ipynb: 9 celdas de código ejecutadas
07_modelo_nulo.ipynb: 5 celdas de código ejecutadas
08_cortes.ipynb: 6 celdas de código ejecutadas
09_cartografia.ipynb: 5 celdas de código ejecutadas
MANIFEST: data/lima4_drive.graphml OK
MANIFEST: data/lima4_drive.gpkg OK
MANIFEST: data/lima4_distritos.gpkg OK
MANIFEST: data/lima4_pois.gpkg OK
OK

.venv\Scripts\python.exe scripts/check_cifras.py
162 claves citadas, 210 registradas, 0 errores

# Auditoría manual de artículo, cifras, mapas y PDF:
- Resumen (00-titulo-y-resumen.md): 239 palabras (dentro de 200–250) · 5 palabras clave (dentro de 3–5)
- Cifras del artículo (00–08): 0 cifras de resultado sin ancla; 162/162 anclas válidas y coherentes con el texto visible
- Afirmaciones territoriales verificadas contra data/ y reports/: Tabla 2 (5/5 intersecciones y tipos highway exactos),
  corredores no arteriales (Berlín: 11, 28 de Julio: 6, Juan de Arona: 11, Canaval: 8), top 4 por longitud en travel_time
  (Vía Expresa 6 538 m, Tomás Marsano 4 230 m, Andrés Aramburú 2 806 m, Angamos Este 2 728 m), Barranco (Grau 16,
  República de Panamá 14, Vía Expresa 3) y diagonales de Miraflores (Del Ejército, Roca y Boloña, Santa Cruz)
- Anexo A: datos.hash_grafo == MANIFEST.sha256[lima4_drive.graphml] (2dfc2a0c1b370898...) y datos.fecha_osm OK
- Mapas 1–4 (docs/img/mapa1–mapa4): todos en EPSG:32718 con límites y nombres distritales, barra de escala (1 km),
  flecha de norte (N), leyenda, paleta clara y atribución OSM (ODbL)
- PDF exportado (docs/articulo/articulo.pdf, 18 páginas, 3.7 MB): revisado página por página; fórmulas MathJax,
  4 tablas, 2 figuras y 4 mapas renderizados y legibles, sin comentarios HTML residuales ni LaTeX crudo
- AGENTS.md: 11 835 caracteres (<= 12 000)
```

## Rúbrica en juego
| Criterio | Peso | Comentario |
|---|---|---|
| Visualización y cartografía | 15 % | Excelente cobertura en T9: 4 mapas limpios en `EPSG:32718` con límites y nombres distritales, escala (`1 km`), norte (`N`), leyenda, paletas adecuadas y atribución OSM. Cubren contraste de betweenness por aristas (`length` vs `travel_time`, Mapa 1), contraste con arteriales de OSM (Mapa 2), panel comparativo por distrito (Mapa 3) y cortes dirigidos + puentes no triviales + puentes físicos OSM + POIs por categoría (Mapa 4). Todas las figuras y tablas se citan y comentan en el texto. |
| Interpretación y explicabilidad | 20 % | Muy sólida en T10: conecta con las teorías del curso (redes espaciales/planares, ausencia de hubs, mundo pequeño con matices, percolación y resiliencia), discute equipamiento (POIs sin sobreinterpretar), barreras físicas (Vía Expresa, Quebrada de Armendáriz, Costa Verde), completitud de OSM, sensibilidad de parámetros y efectos de borde, y mantiene rigor absoluto al hablar siempre de **flujo potencial** y nunca de tráfico real (`AGENTS.md` §3.9). |
| Comunicación (exposición y video) | 10 % | Artículo claro, directo y bien estructurado en la plantilla completa del enunciado (resumen de 239 palabras, 5 palabras clave, secciones 1–8 y PDF de 18 páginas legible con MathJax). Quedan pulidos menores de paginación/orden de mapas (H3) y citas APA (H2). |
| Reproducibilidad y código | 10 % | `scripts/ejecutar_todo.py` ahora registra automáticamente `datos.hash_grafo`, `datos.fecha_osm` y `version.*` en `reports/cifras.json`, y `scripts/exportar_articulo.py` compila HTML + PDF sin editar cifras a mano. `verificar_sin_ejecutar.py` y `check_cifras.py` (162 claves citadas) pasan en verde. Quedan ajustes menores de texto (H1) y seguimiento de autoría Git en T10/T11/T12 (H4). |

### Lista de revisión (T9, T10 y `AGENTS.md` §3)
- **T9:** Cumple ambos criterios (4 mapas en `EPSG:32718` con límites, escala, norte, leyenda y paletas claras, integrando aristas `length`/`travel_time`, arteriales, comparación por distrito, cortes, puentes y POIs).
- **T10:** Cumple los 11 criterios (plantilla completa 00–08, resumen 239 palabras, 5 palabras clave, §1–§6 con todos los temas exigidos, 100 % de figuras y tablas citadas y comentadas, flujo potencial sin afirmar aforos reales, 162 cifras ancladas sin cifras a mano, referencias reales en APA con atribución a OSM, Anexo 8 con consulta/fecha/versiones/hash exacto y PDF legible exportado).
- **`AGENTS.md` §3 (1–11):** Todas las restricciones 1–11 verificadas en verde.

## Hallazgos
Sin hallazgos bloqueantes. Los siguientes hallazgos menores pueden corregirse antes de integrar `feature/C-mapas-articulo` (o durante T11 en el caso de `README.md`/autoría) sin necesidad de ronda 2:

### H1: `03-metodologia.md` indica "nueve notebooks (`notebooks/01`–`09`)", pero el pipeline tiene ocho · MENOR
- Dónde: `docs/articulo/03-metodologia.md` (línea 3) y `docs/articulo/08-anexos.md` (línea 41).
- Evidencia: El commit `67bb4fe` eliminó `notebooks/06_cartografia.ipynb` y creó `notebooks/09_cartografia.ipynb`, por lo que existen **8** notebooks (`01`–`05` y `07`–`09`, como refleja `AGENTS.md` §2 y `verificar_sin_ejecutar.py`). Sin embargo, `03-metodologia.md` dice *"nueve notebooks (`notebooks/01`–`09`)"*.
- Corrección: Cambiar a *"ocho notebooks (`01`–`05` y `07`–`09`)"* en `03-metodologia.md` y especificar `01`–`05`, `07`–`09` en el Anexo C, y volver a exportar el PDF.

### H2: Dos entradas en `07-referencias.md` no se citan en el texto y detalle de formato APA 7 · MENOR
- Dónde: `docs/articulo/07-referencias.md` (líneas 6, 34 y 44).
- Evidencia: `Barabási (2016)` y `Newman (2010)` figuran en Referencias pero no tienen cita en `01`–`06` (en APA 7 toda referencia debe citarse en el texto). Asimismo, `Virtanen, P., Gommers, R., Oliphant, T. E., et al. (2020)` usa `et al.` en la lista de referencias (en APA 7 para 21+ autores se listan los primeros 19 seguidos de `...` y el último autor). Conviene también añadir la cita explícita `(OpenStreetMap contributors, 2026)` en §3.1.
- Corrección: Citar `Barabási (2016)` y `Newman (2010)` en §2 y `(OpenStreetMap contributors, 2026)` en §3.1 (o retirar las que no se citen), y ajustar la referencia de Virtanen et al. al formato APA 7.

### H3: Orden de aparición de `Mapa 3` antes que `Mapa 1`–`2` y encabezados huérfanos en `articulo.pdf` · MENOR
- Dónde: `docs/articulo/04-resultados.md` (líneas 29, 58, 76, 113), `scripts/exportar_articulo.py` (CSS líneas 28–41) y `docs/articulo/articulo.pdf` (págs. 3, 6–7, 13, 15, 17).
- Evidencia: En §4.1 aparece *Mapa 3* (pág. 8) antes que *Mapa 1* (pág. 9) y *Mapa 2* (pág. 10). Además, en el PDF varios títulos quedan solos al final de página (`3. Metodología` en pág. 3, `*Tabla 1.*` en pág. 6 separado de su tabla en pág. 7, `5. Discusión` / `5.1` en pág. 13, `Trabajos futuros.` en pág. 15 y `Anexo C.` en pág. 17).
- Corrección: Añadir `page-break-after: avoid; break-after: avoid;` a `h1, h2` y a los pies de tabla en `scripts/exportar_articulo.py` antes de re-exportar el PDF (y opcionalmente alinear la numeración de los mapas con su orden de aparición en §4).

### H4: Autoría Git en Bloque C (`T9` de Dayana, `T10` entre los tres) y actualización de `README.md` en T11 · MENOR
- Dónde: Commits `67bb4fe`, `f57951d` y `e8b42b0` en `feature/C-mapas-articulo`; `README.md` (línea 34 aún dice `Pipeline 01–06`).
- Evidencia: Los 3 commits de esta rama figuran bajo `Jose Villanueva <jjvillanueva.aramburu@gmail.com>`, mientras que `T9` pertenece a Dayana y `T10` al equipo completo (`AGENTS.md` §1 y §4).
- Corrección: Coordinar commits propios con identidad Git real de Jorge y Dayana en los ajustes de T10/T11/T12 antes del PR final, y actualizar la referencia a los notebooks en `README.md` durante T11.

## Cómo explicarlo en la exposición
Elaboramos cuatro mapas definitivos en proyección métrica `EPSG:32718` que sintetizan visualmente todo el estudio: cómo cambia la concentración de corredores al pasar de longitud a tiempo de viaje, qué segmentos críticos coinciden o no con la jerarquía arterial de OSM, cómo contrastan los cuatro distritos en densidad, eficiencia, completitud y vulnerabilidad, y dónde se concentran los cortes dirigidos, los puentes y los 349 POI atractores. Todo se integra en un artículo científico reproducible exportado a PDF en el que las 162 cifras citadas —incluidos el hash SHA-256 del grafo, la fecha de los datos de OSM y las versiones del entorno— están verificadas automáticamente contra `reports/cifras.json`, interpretando siempre la betweenness como flujo potencial y no como tráfico observado.
