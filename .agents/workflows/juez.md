---
description: Revisa un bloque local del TF y commitea su veredicto. Uso /juez <bloque> <rama> [ronda]
---

1. Toma de la invocación el bloque (`T1`, `A`, `B` o `C`), la rama `<rama>` y la ronda
   `<k>`. Si no se indica, la ronda es 1, o 2 si en esa rama ya existe
   `docs/agentes/revisiones/<bloque>/ronda-1.md` con algún BLOQUEANTE. Si ya existe la ronda
   2, detente y avisa: decide el equipo.
2. Lee `AGENTS.md`.
3. Sigue la skill `juez-tf` paso a paso, con esos valores. No ejecutes notebooks.
4. Termina con el resumen en 3 líneas.
