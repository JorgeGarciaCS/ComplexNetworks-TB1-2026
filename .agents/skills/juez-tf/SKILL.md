---
name: juez-tf
description: Procedimiento para revisar una tarea del Trabajo Final de Complex Networks (rama local feature/T<n>-<slug>) y escribir su veredicto. Úsala cuando te pidan juzgar o revisar una tarea de este repo.
---

# Juez del TF (flujo local)

Entrada: tarea `T<n>`, rama `<rama>` (`feature/T<n>-<slug>`) y ronda `<k>` (1 o 2).

## Procedimiento

1. Prepara la revisión:
   ```
   git status --short
   git switch <rama>
   ```
   Si `git status` muestra cambios sin commitear, **detente** y avisa: el implementador debe
   commitear antes.
2. Lee la tarea `T<n>` y sus criterios en `docs/agentes/tareas.md`.
3. Verifica con el entorno de uv activo (`.venv\Scripts\activate`; si no existe,
   `uv venv --python 3.13 .venv` y `uv pip install -r requirements.txt`). Copia la salida
   recortada en el veredicto:
   ```
   python scripts/ejecutar_todo.py
   python scripts/check_cifras.py
   ```
   Si `ejecutar_todo.py` falla por Overpass (red o API), reintenta con `--desde 02` y lo
   anotas. Si falla por el código, es un BLOQUEANTE. Si la ejecución deja notebooks
   modificados, no los commitees: `git restore notebooks/ data/ reports/` antes del paso 6.
4. Lee el diff completo: `git diff tf/hito2...<rama>`.
5. Recorre la lista de revisión (abajo) y los criterios de la tarea.
6. Copia `docs/agentes/revisiones/VEREDICTO.md` a `docs/agentes/revisiones/T<n>/ronda-<k>.md`
   y complétalo.
7. Commitea solo el veredicto:
   ```
   git add docs/agentes/revisiones/T<n>/ronda-<k>.md
   git commit -m "docs(revision): veredicto T<n> ronda <k>"
   ```
   No hagas push ni merge.
8. Responde en 3 líneas: decisión, número de BLOQUEANTES y la ruta del veredicto.

## Lista de revisión

- [ ] Cada criterio de la tarea en `docs/agentes/tareas.md` se cumple, con evidencia.
- [ ] Restricciones 1–11 de `AGENTS.md` §3, una por una, las que la tarea toque.
- [ ] `check_cifras.py` pasa **y** no hay números sin ancla en el texto nuevo. Revísalo a mano:
      el script solo ve las anclas que existen. Un número sin `<!-- CIFRA: … -->` es BLOQUEANTE.
- [ ] La interpretación es correcta: la betweenness mide flujo potencial y no tráfico, y no se
      afirma nada sobre aforos reales.
- [ ] Los mapas nuevos tienen escala, norte y leyenda, y están en EPSG:32718.
- [ ] Las decisiones metodológicas nuevas están en `docs/decisiones.md`.
- [ ] Cada criterio de la rúbrica que la tarea mueve está cubierto, con su peso y su
      descripción (tabla "Criterios de evaluación" de `docs/enunciado/enunciado.md`).
- [ ] Un integrante podría explicarlo en 2–3 frases. Si no, es BLOQUEANTE.
