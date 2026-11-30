# Veredicto: FINAL · Ronda 2
- Juez: Antigravity (Gemini) · Rama: `tf/hito2` @ `56f05ee` (comparada contra `main`) · Fecha: 2026-11-29
- Pedido por: Jose Villanueva
- Decisión: APROBADO
- Uso de IA: Revisión de Ronda 2 sin ejecución de notebooks por Antigravity (Gemini), verificando el cierre del BLOQUEANTE (`H1`) y de los menores (`H2`–`H4`) de la Ronda 1 mediante `scripts/verificar_sin_ejecutar.py`, `scripts/check_cifras.py`, el diff `8d9998d...56f05ee`, `docs/agentes/revisiones/FINAL/respuesta-1.md`, la sincronía de `docs/articulo/articulo.html` y la inspección visual del PDF regenerado (`docs/articulo/articulo.pdf`, 19 páginas).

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

.venv\Scripts\python.exe scripts/check_cifras.py --autoprueba
autoprueba OK: detecta valores distintos y claves inexistentes

.venv\Scripts\python.exe scripts/check_cifras.py
162 claves citadas, 210 registradas, 0 errores

# Auditoría de cierre (8d9998d...56f05ee):
- H1: docs/guion_exposicion.md:41 ahora ancla 10.7 % (cortes.f_mitad.dirigido) y 15.3 % (cortes.f_mitad.aleatorio.media);
  0 cifras de resultado sin ancla en todos los documentos vigilados (00–08, guion_video.md, guion_exposicion.md, README.md)
- H2: guion_video.md, guion_exposicion.md, 00-titulo-y-resumen.md y 05-discusion.md distinguen Spearman nodos (0.811) y
  aristas (0.81), aclaran "en su versión no dirigida" para 0.8099 y precisan "las cuatro primeras" sobre Angamos
- H3: requirements-lock.txt sin seaborn y con pywinpty==3.1.2 ; sys_platform == "win32"; ci.yml con Python 3.13,
  comentario actualizado y verificar_sin_ejecutar.py en el job obligatorio
- H4: AGENTS.md §2 incluye fig_distribucion_grado.png y fig_curvas_cortes.png (11 660 caracteres <= 12 000); D9 documenta
  umbral de 10 nodos; 03-metodologia.md remite a "Anexo A (sección 8)"; 08-anexos.md incluye requirements-lock.txt y data/cache/
- Artículo regenerado: Resumen = 240 palabras (200–250); articulo.html coincide byte a byte con 00–08 (0 comentarios, 0 '$' crudos);
  articulo.pdf (19 páginas, 3.7 MB) revisado visualmente con páginas 1, 4, 14, 18 y 19 limpias y bien paginadas
```

## Rúbrica en juego
| Criterio | Peso | Comentario |
|---|---|---|
| Construcción y calidad del dato | 15 % | Coherente y completo de principio a fin (`01`–`03`, `data/cache/`, `metadata_descarga.json`, `MANIFEST.sha256` 4/4 OK). |
| Rigor en el análisis de red | 30 % | Completo y alineado entre notebooks (`04`–`08`), `src/redes.py`, `docs/decisiones.md` (D1–D12 cerradas, incluido umbral de 10 nodos en D9) y artículo (`03-metodologia.md` con Spearman y fórmula de Jaccard). |
| Visualización y cartografía | 15 % | 4 mapas definitivos en `EPSG:32718` y 2 figuras analíticas en orden secuencial, legibles y coherentes con el texto en `articulo.pdf`. |
| Interpretación y explicabilidad | 20 % | Consistente entre artículo, decisiones y ambos guiones tras cerrar H2 (Spearman nodos vs aristas, eficiencia dirigida vs no dirigida, top 4 en Angamos) y sin afirmaciones sobre tráfico observado (`AGENTS.md` §3.9). |
| Reproducibilidad y código | 10 % | Cierre total de T11 y `AGENTS.md` §3.8 tras resolver H1, H3 y H4: 0 cifras sin ancla en documentos vigilados, `requirements-lock.txt` multiplataforma y limpio, `ci.yml` en Python 3.13 con `verificar_sin_ejecutar.py` obligatorio y `AGENTS.md` ≤ 12 000 caracteres. |
| Comunicación (exposición y video) | 10 % | Artículo PDF final listo (19 páginas, resumen de 240 palabras), `docs/guion_video.md` y borrador `docs/guion_exposicion.md` pulidos y anclados. Quedan los pasos finales no bloqueantes propios de T12 (`EN CURSO` en `tareas.md`): PPT de Dayana, ajuste al PPT, grabación del video con enlace en `README.md`, y PR `tf/hito2 → main` con tag `tf-v1`. |

## Hallazgos
Sin hallazgos bloqueantes ni menores abiertos. Estado de los hallazgos de la Ronda 1:

### H1: Cifras de resultados sin ancla (`10.7 % frente a 15.3 %`) en `docs/guion_exposicion.md` · RESUELTO
- Dónde: `docs/guion_exposicion.md`, línea 41 (fila `D9`).
- Evidencia: Commit `fd07c0b` añade `<!-- CIFRA: cortes.f_mitad.dirigido = 10.7 -->` y `<!-- CIFRA: cortes.f_mitad.aleatorio.media = 15.3 -->` junto a ambos valores. `check_cifras.py` pasa con 162 claves citadas y 0 errores, y la revisión manual confirma 0 cifras sin ancla en todos los documentos vigilados (`AGENTS.md` §3.8 en verde).
- Corrección: Ninguna pendiente.

### H2: Precisiones cruzadas en guiones y artículo (Spearman nodos/aristas, eficiencia `0.709` vs `0.8099`, "todas sobre Angamos") · RESUELTO (MENOR)
- Dónde: `docs/guion_video.md`, `docs/guion_exposicion.md`, `docs/articulo/00-titulo-y-resumen.md` y `docs/articulo/05-discusion.md`.
- Evidencia: Commit `fd07c0b` añade Spearman en tramos/aristas (`0.81`) junto a intersecciones/nodos (`0.811`), precisa *"en nodos"* en el resumen (240 palabras), aclara *"en su versión no dirigida"* al reportar `0.8099` en ambos guiones, y sustituye *"todas"* por *"las cuatro primeras"* / *"Las cuatro intersecciones"* sobre Angamos.
- Corrección: Ninguna pendiente.

### H3: `requirements-lock.txt` (`pywinpty`, `seaborn`) y `.github/workflows/ci.yml` · RESUELTO (MENOR)
- Dónde: `requirements-lock.txt` y `.github/workflows/ci.yml`.
- Evidencia: Commit `fd07c0b` elimina `seaborn` de `requirements-lock.txt`, agrega el marcador `pywinpty==3.1.2 ; sys_platform == "win32"`, actualiza `ci.yml` a Python `3.13`, corrige el comentario de `03`/Overpass y agrega `python scripts/verificar_sin_ejecutar.py` al job obligatorio `cifras`.
- Corrección: Ninguna pendiente.

### H4: Desajustes documentales entre `AGENTS.md`, `docs/articulo/` y `docs/decisiones.md` · RESUELTO (MENOR)
- Dónde: `AGENTS.md` §2, `docs/decisiones.md` (D9), `docs/articulo/03-metodologia.md`, `docs/articulo/08-anexos.md`, `docs/articulo/articulo.html` y `docs/articulo/articulo.pdf`.
- Evidencia: Commit `fd07c0b` completa las dos figuras en `AGENTS.md` §2 (11 660 caracteres ≤ 12 000), documenta el umbral de 10 nodos en D9, actualiza la referencia al *"Anexo A (sección 8)"* en `03-metodologia.md`, añade `requirements-lock.txt` y `data/cache/` al Anexo B, y regenera `articulo.html` (exacto) y `articulo.pdf` (19 páginas verificadas).
- Corrección: Ninguna pendiente (el enlace del video en `README.md` y la fila `FINAL` del PR quedan para el cierre de T12).

## Cómo explicarlo en la exposición
El Trabajo Final queda verificado de extremo a extremo sin discrepancias: ocho notebooks ejecutados en orden sobre la red vehicular de Miraflores, San Isidro, Surquillo y Barranco (con caché de Overpass, hashes SHA-256 y entorno fijado para Python 3.13), un artículo científico reproducible exportado a PDF en el que las 162 cifras citadas están ancladas al código, y guiones alineados que distinguen entre nodos y aristas, entre eficiencia dirigida y no dirigida, y entre flujo potencial y tráfico observado.
