---
name: responder-revision
description: Responde al veredicto del juez sobre una tarea del TF, hallazgo por hallazgo (ACEPTO con commit o REBATO con evidencia). Úsala cuando llegue un veredicto en docs/agentes/revisiones/T<n>/ronda-<k>.md.
---

# Responder a una revisión (flujo local)

Entrada: tarea `T<n>` y ronda `<k>`. El juez ya commiteó el veredicto en la rama de la tarea.

1. Asegúrate de estar en la rama de la tarea y de tener el commit del juez:
   ```
   git switch feature/T<n>-<slug>
   git log --oneline -3
   ```
   Debe aparecer `docs(revision): veredicto T<n> ronda <k>`. Si no aparece, detente y avisa.
2. Lee el veredicto **entero** (`docs/agentes/revisiones/T<n>/ronda-<k>.md`). No lo edites.
3. Por cada hallazgo `H<i>`, decide:
   - **ACEPTO:** corrígelo con un commit `fix(<área>): <qué> (T<n> H<i>)`. Luego vuelve a
     correr lo afectado: `python scripts/ejecutar_todo.py --desde <NN>` y
     `python scripts/check_cifras.py`.
   - **REBATO:** solo con evidencia reproducible: la salida de una celda o un comando, una
     cita de `docs/enunciado/enunciado.md` o de `docs/course-knowledge.md`. **Ningún BLOQUEANTE se
     rebate sin evidencia reproducible.**
4. Escribe `docs/agentes/revisiones/T<n>/respuesta-<k>.md`:

   ```markdown
   # Respuesta: T<n> · Ronda <k>
   | Hallazgo | Decisión | Evidencia / commit |
   |---|---|---|
   | H1 | ACEPTO | `abc1234` |
   | H2 | REBATO | <salida o cita> |
   ```
5. Commitea con `docs(revision): respuesta T<n> ronda <k>` y deja el árbol limpio.
6. Avisa al humano de que puede pedir la ronda siguiente con
   `/juez T<n> feature/T<n>-<slug> <k+1>`. Hay máximo 2 rondas. No hagas push.
