# Artículo científico (Hito 2)

Sigue la plantilla del Anexo del enunciado (`docs/enunciado/enunciado.md`). Hay un archivo por
bloque, en orden:

| Archivo | Contenido |
|---|---|
| `00-titulo-y-resumen.md` | Título, autores, resumen (200–250 palabras) y palabras clave |
| `01-introduccion.md` … `06-conclusiones.md` | Secciones 1 a 6 |
| `07-referencias.md` | APA 7, con la atribución obligatoria a OpenStreetMap y sus contribuyentes |
| `08-anexos.md` | Consulta exacta, fecha, versiones, hash del grafo, tablas y uso de IA |
| `articulo.pdf` | Versión entregable (generada; no editar a mano) |

Toda cifra lleva su ancla de cifra (ver `AGENTS.md` §9); `python scripts/check_cifras.py`
revisa los archivos `NN-*.md` de esta carpeta.

**Exportar** (une las secciones, quita las anclas, renderiza las fórmulas y lo imprime con
Edge o Chrome en modo headless):

```
python scripts/exportar_articulo.py
```

Las figuras se leen de `docs/img/`; si cambian, hay que volver a exportar.
