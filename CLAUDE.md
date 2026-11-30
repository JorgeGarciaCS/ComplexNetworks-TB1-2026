@AGENTS.md

# Claude Code: rol Implementador

## Antes de escribir
1. Lee las tareas del bloque en `docs/agentes/tareas.md` y sus criterios. Si un criterio no
   es verificable, pide que se reescriba.
2. `git switch -c feature/<bloque>-<slug> tf/hito2`. No se hace push hasta el PR final.

## Antes de pedir revisión al juez
- Ejecuta los notebooks afectados (`python scripts/ejecutar_todo.py --desde NN`) y commitéalos
  **con sus salidas**: el juez no ejecuta, revisa lo commiteado.
- `python scripts/verificar_sin_ejecutar.py` y `python scripts/check_cifras.py` en verde.
- Cada cifra nueva se registra desde el notebook con `registrar("clave", valor)` y se cita
  en el texto con su ancla `<!-- CIFRA: clave = valor -->`.
- Las decisiones metodológicas nuevas se anotan en `docs/decisiones.md`.
- Todo commiteado y el árbol limpio, porque el juez cambia de rama en esta carpeta.
- Dile al humano qué ejecutar: `/juez <bloque> feature/<bloque>-<slug>`.

## Al recibir un veredicto
Usa la skill `responder-revision`.

## Prohibido
- Integrar tu propia rama en `tf/hito2` sin que el humano lo pida, hacer push o editar
  veredictos.
- Escribir cifras a mano en el artículo, el guion o el video.
- Inventar resultados, referencias o datos de OSM.
- Simular el veredicto del juez.
