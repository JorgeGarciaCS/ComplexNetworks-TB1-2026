# Respuesta: C · Ronda 1

Decisión del juez: APROBADO CON MENORES, sin ronda 2.

| Hallazgo | Decisión | Evidencia / commit |
|---|---|---|
| H1 | ACEPTO | `a9c685f`. `03-metodologia.md`, Anexo C y `README.md` dicen ahora ocho notebooks (`01`–`05` y `07`–`09`) y explican el paso de `06` a `09`. |
| H2 | ACEPTO | `a9c685f`. §2.1 cita a Newman (2010) y Barabási (2016); §3.1 cita a OpenStreetMap contributors (2026). La referencia de SciPy pasa a formato APA 7 de software (SciPy developers, s. f.), sin la lista abreviada con *et al.* Las 15 referencias se citan en el texto (comprobado con un script sobre `00`–`06`). |
| H3 | ACEPTO | `a9c685f`. El Mapa 3 se movió a §4.4 (los mapas aparecen 1, 2, 3, 4). `exportar_articulo.py` agrupa cada título, pie de tabla e imagen con el bloque siguiente en un contenedor que no se parte entre páginas; en el PDF (19 páginas) ningún título ni pie de tabla queda al pie de una página (revisado renderizando las páginas). |
| H4 | ACEPTO (parcial) | `a9c685f` actualiza el `README.md`. La autoría de Jorge y Dayana requiere sus commits con su identidad de git real: queda para T11. |

Verificación: `verificar_sin_ejecutar.py` → OK; `check_cifras.py` → 162 claves citadas, 0 errores.
