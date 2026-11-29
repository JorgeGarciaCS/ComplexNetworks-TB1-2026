---
name: juez-tf
description: Procedimiento para revisar un bloque de tareas del Trabajo Final de Complex Networks (rama local feature/<bloque>-<slug>) sin ejecutar notebooks, y escribir su veredicto. Úsala cuando te pidan juzgar o revisar un bloque o una tarea de este repo.
---

# Juez del TF (flujo local corto)

Entrada: bloque `<bloque>` (`T1`, `A`, `B` o `C`), rama `<rama>` y ronda `<k>` (1, o 2 solo
si la ronda 1 tuvo BLOQUEANTES).

## Procedimiento

1. Prepara la revisión:
   ```
   git status --short
   git switch <rama>
   ```
   Si `git status` muestra cambios sin commitear, **detente** y avisa: el implementador debe
   commitear antes.
2. Lee en `docs/agentes/tareas.md` qué tareas forman el bloque y sus criterios.
   **En la ronda 2**, lee además `ronda-1.md` y `respuesta-1.md`, y revisa **solo** los
   BLOQUEANTES de la ronda 1.
3. Verifica **sin ejecutar notebooks**. Copia la salida en el veredicto:
   ```
   .venv\Scripts\python.exe scripts/verificar_sin_ejecutar.py
   .venv\Scripts\python.exe scripts/check_cifras.py
   ```
   El primero comprueba que los notebooks commiteados se ejecutaron completos, en orden y sin
   errores, y que los hashes de `data/MANIFEST.sha256` coinciden. Si falla, es BLOQUEANTE.
4. Contrasta a mano las cifras: cada valor nuevo de `reports/cifras.json` debe coincidir con
   lo que imprimen las salidas commiteadas de los notebooks.
5. Lee el diff completo: `git diff tf/hito2...<rama>`.
6. Recorre la lista de revisión (abajo).
7. Copia `docs/agentes/revisiones/VEREDICTO.md` a
   `docs/agentes/revisiones/<bloque>/ronda-<k>.md` y complétalo.
8. Commitea solo el veredicto:
   ```
   git add docs/agentes/revisiones/<bloque>/ronda-<k>.md
   git commit -m "docs(revision): veredicto <bloque> ronda <k>"
   ```
   No hagas push ni merge.
9. Responde en 3 líneas: decisión (APROBADO, APROBADO CON MENORES o CAMBIOS), número de
   BLOQUEANTES y la ruta del veredicto.

## Lista de revisión

- [ ] Cada criterio de las tareas del bloque se cumple, con evidencia.
- [ ] Restricciones 1–11 de `AGENTS.md` §3, una por una, las que el bloque toque.
- [ ] `check_cifras.py` pasa **y** no hay números sin ancla en el texto nuevo. Revísalo a mano:
      el script solo ve las anclas que existen. Un número sin `<!-- CIFRA: … -->` es BLOQUEANTE.
- [ ] La interpretación es correcta: la betweenness mide flujo potencial y no tráfico, y no se
      afirma nada sobre aforos reales.
- [ ] Los mapas nuevos tienen escala, norte y leyenda, y están en EPSG:32718.
- [ ] Las decisiones metodológicas nuevas están en `docs/decisiones.md`.
- [ ] Cada criterio de la rúbrica que el bloque mueve está cubierto, con su peso y su
      descripción (tabla "Criterios de evaluación" de `docs/enunciado/enunciado.md`).
- [ ] Un integrante podría explicarlo en 2–3 frases. Si no, es BLOQUEANTE.
