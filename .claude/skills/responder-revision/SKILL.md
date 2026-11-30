---
name: responder-revision
description: Responde al veredicto del juez sobre un bloque del TF, hallazgo por hallazgo (ACEPTO con commit o REBATO con evidencia). Úsala cuando llegue un veredicto en docs/agentes/revisiones/<bloque>/ronda-<k>.md.
---

# Responder a una revisión (flujo local corto)

Entrada: bloque `<bloque>` y ronda `<k>`. El juez ya commiteó el veredicto en la rama del
bloque.

1. Asegúrate de estar en la rama del bloque y de tener el commit del juez:
   ```
   git switch feature/<bloque>-<slug>
   git log --oneline -3
   ```
   Debe aparecer `docs(revision): veredicto <bloque> ronda <k>`. Si no aparece, detente y
   avisa.
2. Lee el veredicto **entero** (`docs/agentes/revisiones/<bloque>/ronda-<k>.md`). No lo edites.
3. Por cada hallazgo `H<i>`, decide:
   - **ACEPTO:** corrígelo con un commit `fix(<área>): <qué> (<bloque> H<i>)`. Vuelve a correr
     lo afectado (`python scripts/ejecutar_todo.py --desde <NN>`), deja los notebooks
     commiteados con sus salidas y comprueba `python scripts/verificar_sin_ejecutar.py` y
     `python scripts/check_cifras.py`.
   - **REBATO:** solo con evidencia reproducible: la salida de una celda o un comando, o una
     cita de `docs/enunciado/enunciado.md` o de `docs/course-knowledge.md`. **Ningún
     BLOQUEANTE se rebate sin evidencia reproducible.**
4. Escribe `docs/agentes/revisiones/<bloque>/respuesta-<k>.md`:

   ```markdown
   # Respuesta: <bloque> · Ronda <k>
   | Hallazgo | Decisión | Evidencia / commit |
   |---|---|---|
   | H1 | ACEPTO | `abc1234` |
   | H2 | REBATO | <salida o cita> |
   ```
5. Commitea con `docs(revision): respuesta <bloque> ronda <k>` y deja el árbol limpio.
6. Avisa al humano:
   - si la ronda tuvo **BLOQUEANTES**: puede pedir la ronda 2 con
     `/juez <bloque> feature/<bloque>-<slug> 2`, que revisa solo esos hallazgos;
   - si fue **APROBADO CON MENORES**: puede integrar directamente
     (`git switch tf/hito2` y `git merge --no-ff feature/<bloque>-<slug>`).

   No hagas push.
