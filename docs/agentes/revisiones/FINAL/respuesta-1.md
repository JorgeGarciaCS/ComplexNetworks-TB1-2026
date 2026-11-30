# Respuesta: FINAL · Ronda 1

| Hallazgo | Decisión | Evidencia / commit |
|---|---|---|
| H1 | ACEPTO | `fd07c0b`. La fila D9 de `docs/guion_exposicion.md` cita 10.7 % y 15.3 % con sus anclas (`cortes.f_mitad.dirigido`, `cortes.f_mitad.aleatorio.media`). `check_cifras.py`: 0 errores. |
| H2 | ACEPTO | `fd07c0b`. (1) Los dos guiones citan Spearman en intersecciones (0.811) y en tramos (0.81); el resumen y la discusión dicen "en nodos" (y "en aristas" en 5.1); el resumen queda en 240 palabras. (2) La eficiencia de 0.8099 se presenta como la de la versión no dirigida. (3) "Las cuatro primeras" intersecciones están sobre Angamos. |
| H3 | ACEPTO | `fd07c0b`. `requirements-lock.txt` se regeneró con `uv pip freeze` del entorno limpio del clon (instalado solo desde `requirements.txt`): sin `seaborn` ni herramientas de verificación, y `pywinpty` con el marcador `sys_platform == "win32"`. `ci.yml` usa Python 3.13, el comentario obsoleto se corrigió y el job obligatorio corre también `verificar_sin_ejecutar.py`. |
| H4 | ACEPTO | `fd07c0b`. AGENTS §2 lista `fig_distribucion_grado.png` y `fig_curvas_cortes.png` (11 778 caracteres); D9 documenta el umbral de 10 nodos; `03-metodologia.md` remite al "Anexo A (sección 8)"; `08-anexos.md` menciona `requirements-lock.txt` y `data/cache/`. PDF regenerado (19 páginas, 0 `$` sin renderizar). El enlace del video y la fila FINAL del PR se completan al cerrar T12. |

Verificación: `verificar_sin_ejecutar.py` → OK; `check_cifras.py` y `--autoprueba` → 162 claves citadas, 0 errores.
