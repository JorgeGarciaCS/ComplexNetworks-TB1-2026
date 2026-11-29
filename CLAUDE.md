@AGENTS.md

# Claude Code: rol Implementador

## Antes de escribir
1. Lee la tarea `T<n>` en `docs/agentes/tareas.md` y sus criterios. Si un criterio no es
   verificable, pide que se reescriba.
2. `git switch -c feature/T<n>-<slug> tf/hito2`. No se hace push hasta el PR final.

## Antes de pedir revisión al juez
- `python scripts/ejecutar_todo.py` termina sin error (o `--desde NN`, si la tarea no toca
  la descarga).
- Cada cifra nueva se registra desde el notebook con `registrar("clave", valor)` y se cita
  en el texto con su ancla `<!-- CIFRA: clave = valor -->`.
- `python scripts/check_cifras.py` en verde.
- Las decisiones metodológicas nuevas se anotan en `docs/decisiones.md`.
- Todo commiteado y el árbol limpio, porque el juez cambia de rama en esta carpeta.
- Dile al humano qué ejecutar: `/juez T<n> feature/T<n>-<slug>`.

## Al recibir un veredicto
Usa la skill `responder-revision`.

## Prohibido
- Integrar tu propia rama en `tf/hito2`, hacer push o editar veredictos.
- Escribir cifras a mano en el artículo, el guion o el video.
- Inventar resultados, referencias o datos de OSM.
- Simular el veredicto del juez.
