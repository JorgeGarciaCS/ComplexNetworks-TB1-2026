# Guía para Claude: organización multiagente del TF de Complex Networks

> **Cómo usar este archivo:** cópialo a la raíz del repo `JorgeGarciaCS/ComplexNetworks-TB1-2026`
> y dile a Claude Code: *"Lee `GUIA-TF.md` y monta la organización siguiendo sus pasos."*
> Claude hace las preguntas de la Fase 0 antes de crear nada. Al terminar, el archivo se mueve
> a `docs/agentes/`.

Versión reducida de `GUIA-ORGANIZACION-MULTIAGENTE.md` (TF de CC65), adaptada a un proyecto
de **análisis de datos con notebooks**, no de software. Se mantiene la idea central:
**quien escribe no se aprueba a sí mismo, cada cifra sale del código y el equipo puede
defender todo lo que se entrega.** Se quitaron Docker, frontend, detector de carreras,
benchmarks de latencia, Kanban, Dependabot, ramas `develop`/`release`/`integracion`, el
workflow `/debate` y la copia sincronizada de skills.

---

## Contexto ya conocido (no volver a preguntar)

| Dato | Valor |
|---|---|
| Curso | Complex Networks (1ACC0202), UPC 2026-2 |
| Entregable | **Trabajo Final opción 2 — Hito 2 (EB1)**, vence **30/11/2026 19:00 (Lima)**, 2 intentos |
| Enunciado | `Proyecto_Final_Redes_Complejas_OpenStreetMap.docx`: el mismo del parcial; el Hito 2 pide el **artículo científico** completo, la exposición y un video de 10 min |
| Tema | 2. Centralidad y corredores críticos de la red vial |
| Área (Hito 1) | Miraflores, `network_type='drive'`, EPSG:32718 |
| Equipo | Dayana Gomez, Jose Villanueva, Jorge |
| Stack | Python 3, osmnx 2.1.1, networkx, geopandas, numpy, matplotlib, rtree, shapely |
| Estado | notebooks `01`–`06`, 3 mapas, informe preliminar con las secciones 1–3 |

**Rúbrica:** Datos 15 % · Rigor de red 30 % · Cartografía 15 % · Interpretación 20 % ·
Reproducibilidad 10 % · Comunicación 10 %.

**Problema conocido que bloquea:** el grafo tiene **1 369 nodos y 2 678 aristas**, por debajo
del mínimo del enunciado (3 000 / 6 000). Además, el informe del Hito 1 dice "~2500 nodos",
una cifra escrita a mano que no coincide con los notebooks. Es justo el tipo de error que esta
organización debe evitar.

---

## Fase 0 — Preguntas al usuario (no crear nada antes de tenerlas)

1. **Área ampliada:** ¿qué distritos se suman a Miraflores para pasar de 3 000 nodos y
   6 000 aristas? (Ejemplos: Barranco, San Isidro, Surquillo.) ¿Se comparan entre sí?
2. **Reparto:** ¿quién defiende cada parte (datos, centralidad, robustez, artículo, video)?
3. **Juez:** ¿qué herramienta hace de juez? Por defecto, Antigravity (Gemini) u otro agente
   distinto del implementador. ¿Quién lo ejecuta?
4. **Alcance extra:** ¿se incluye la simulación de cortes de vía que se anunció en el
   Hito 1?

---

## Fase 1 — Archivos a crear

```
AGENTS.md                          # fuente única de verdad para todos los agentes
CLAUDE.md                          # @AGENTS.md + solo el rol Implementador
.agents/rules/juez.md              # rol Juez (lo lee Antigravity)
.agents/skills/juez-tf/SKILL.md    # procedimiento del juez
.agents/workflows/juez.md          # /juez <n> <rama>
.claude/skills/responder-revision/SKILL.md
docs/agentes/revisiones/VEREDICTO.md   # plantilla
docs/decisiones.md                 # registro de decisiones metodológicas (una entrada por decisión)
docs/articulo/NN-seccion.md        # artículo según la plantilla del enunciado
reports/cifras.json                # registro único de cifras: clave → valor (lo escriben los notebooks)
scripts/ejecutar_todo.py           # ejecuta 01→NN de principio a fin y falla si alguno falla
scripts/check_cifras.py            # verifica las anclas <!-- CIFRA: … --> contra reports/cifras.json (§2.8)
.github/pull_request_template.md
.github/workflows/ci.yml           # opcional, ver §2.7
```

`data/` se sigue versionando: el enunciado exige guardar el grafo descargado y los
`.graphml` son pequeños. Se añade `data/MANIFEST.sha256` porque el anexo del artículo pide
el **hash del grafo utilizado**.

---

## Fase 2 — Contenido

### 2.1 `AGENTS.md` (≤ 12 000 caracteres, límite de Antigravity)

1. **Qué es:** curso, tema, área, pregunta de investigación ("¿qué intersecciones y
   segmentos concentran el flujo potencial y cuánto coinciden con las vías arteriales de
   OSM?").
2. **Pipeline:** tabla `Notebook | Entrada | Salida | Qué hace`, de `01_descarga_osm` hasta
   el último. Cada notebook lee del disco lo que produjo el anterior.
3. **Restricciones no negociables** (sacadas del enunciado):
   1. el grafo tiene ≥ 3 000 nodos y ≥ 6 000 aristas, y lo comprueba un `assert` en `01`;
   2. todo cálculo de distancia, área o densidad se hace en EPSG:32718, nunca en grados;
   3. `simplify=True`, explicando su efecto sobre el número de nodos;
   4. se reporta el % de valores faltantes en `maxspeed`, `lanes` y `name`, y cómo se trató;
   5. las métricas que dependen de la escala se normalizan por km² o por número de nodos;
   6. si la betweenness es aproximada, se declaran `k` y el error; si es exacta, se dice;
   7. semilla fija `RANDOM_SEED = 42` y se registran la fecha de descarga, la consulta y
      las versiones;
   8. **ninguna cifra a mano:** todo número del artículo, del README o del guion del video
      sale de `reports/cifras.json` y lleva su ancla `<!-- CIFRA: clave = valor -->`
      (§2.8); `python scripts/check_cifras.py` falla si alguna no coincide;
   9. no se afirma nada sobre el flujo vehicular real (no hay datos de aforo);
   10. los mapas llevan escala, norte y leyenda;
   11. el anexo atribuye los datos a OpenStreetMap y a sus contribuyentes, en APA.
4. **Git:** `main` más ramas `feature/<n>-<slug>` / `fix/<n>-<slug>`; todo entra por PR;
   commits convencionales en imperativo (`feat(centralidad): agrega betweenness por
   tiempo`); los 3 integrantes con commits propios; tag `tf-v1` al entregar.
5. **Roles:** Orquestador (Claude en un Project: escribe los issues y decide los empates),
   Implementador (Claude Code), Juez (otro agente, lo ejecuta un humano) y Equipo humano
   (aprueba el merge y defiende). Nadie se aprueba a sí mismo; lo que no trae evidencia no
   cuenta.
6. **Definición de "hecho" del TF:**
   - grafo ampliado que cumple el tamaño mínimo y comparación entre distritos;
   - betweenness de nodos y de aristas, ponderada por **longitud** y por **tiempo de viaje**;
   - ranking (tabla) de intersecciones críticas y contraste con `highway` arterial;
   - métricas globales y locales: circuity, eficiencia global, clustering, closeness,
     PageRank y diámetro;
   - comparación contra un modelo nulo (grilla o grafo aleatorio espacial);
   - simulación de cortes (aleatorios frente a dirigidos por centralidad), si se confirma en
     la Fase 0;
   - artículo completo (resumen de 200–250 palabras, secciones 1–8, APA);
   - al menos 3 mapas;
   - video de 10 min y exposición;
   - `python scripts/ejecutar_todo.py` termina sin error en una máquina limpia.
7. **Comandos:**
   - `pip install -r requirements.txt`
   - `python scripts/ejecutar_todo.py`
   - `python scripts/check_cifras.py`
8. **Estilo:** español; funciones en `src/` cuando un notebook repite lógica; cada decisión
   no obvia se anota en `docs/decisiones.md`; el uso de IA se declara en cada PR.

### 2.2 `CLAUDE.md` (rol Implementador)

```markdown
@AGENTS.md

# Claude Code: rol Implementador

## Antes de escribir
1. Lee el issue y sus criterios. Si uno no es verificable, pide que se reescriba.
2. `git switch -c feature/<n>-<slug> origin/main`.

## Antes de abrir el PR
- `python scripts/ejecutar_todo.py` termina sin error.
- Cada cifra nueva se registra desde el notebook con `registrar("clave", valor)` y se cita
  en el texto con su ancla `<!-- CIFRA: clave = valor -->`.
- `python scripts/check_cifras.py` en verde.
- Las decisiones metodológicas nuevas se anotan en `docs/decisiones.md`.
- La plantilla de PR va completa, incluida "Uso de IA".

## Al recibir un veredicto
Usa la skill `responder-revision`.

## Prohibido
- Hacer merge de tu propio PR o editar veredictos.
- Escribir cifras a mano en el artículo, el guion o el video.
- Inventar resultados, referencias o datos de OSM.
- Simular el veredicto del juez.
```

### 2.3 Rol Juez (`.agents/rules/juez.md` + `.agents/skills/juez-tf/SKILL.md` + `/juez`)

- Lee `AGENTS.md` primero. **Revisa, no implementa.** Escribe solo en
  `docs/agentes/revisiones/PR-<n>/ronda-<k>.md`, en la rama `revision/PR-<n>`.
- Procedimiento:
  1. `git switch --detach origin/<rama>`;
  2. `python scripts/ejecutar_todo.py` y `python scripts/check_cifras.py` (comandos
     directos, sin `make`, para que funcione en Windows);
  3. diff contra `main`;
  4. veredicto desde la plantilla;
  5. commit `docs(revision): veredicto PR-<n> ronda <k>` y push;
  6. resumen en 3 líneas.
- **Lista de revisión:**
  - restricciones 1–11 de AGENTS §3;
  - `check_cifras.py` pasa y **no hay números sin ancla** en el texto (revisarlo a mano:
    el script solo ve las anclas que existen);
  - la interpretación es correcta (la betweenness mide *flujo potencial*, no tráfico);
  - los mapas tienen escala, norte y leyenda;
  - se cubre cada criterio de la rúbrica con su peso;
  - un integrante podría explicarlo.
- **Severidades:** BLOQUEANTE (cifra incorrecta o a mano, viola §3, pierde puntos de
  rúbrica) · MENOR (redacción, estilo). Con un BLOQUEANTE abierto no hay APROBADO.
- **Máximo 2 rondas.** Si en la segunda no hay acuerdo, decide el orquestador y lo anota en
  el veredicto. No hay tiempo para más.

### 2.4 Plantilla `VEREDICTO.md`

```markdown
# Veredicto: PR-<n> · Ronda <k>
- Juez: <agente/modelo> · Rama: `<rama>` @ `<commit>` · Fecha: AAAA-MM-DD
- Decisión: APROBADO | CAMBIOS

## Verificación
<salida recortada de ejecutar_todo.py y check_cifras.py>

## Rúbrica en juego
| Criterio | Peso | Comentario |

## Hallazgos
### H1: <título> · BLOQUEANTE | MENOR
- Dónde: `ruta` / celda · Evidencia: … · Corrección: …

## Cómo explicarlo en la exposición
<2–3 frases que diría un integrante. Si no se puede, es un BLOQUEANTE.>
```

### 2.5 Skill `responder-revision`

Trae la revisión (`git merge --ff-only origin/revision/PR-<n>`) y lee el veredicto entero.
Por cada hallazgo decide **ACEPTO** (con un commit `fix(<área>): … (PR-<n> H<i>)`) o
**REBATO** (con evidencia: salida de una celda, una cita del enunciado o de la teoría del
curso). Lo resume en una tabla `Hallazgo | Decisión | Evidencia/commit` dentro de
`respuesta-<k>.md`. Ningún BLOQUEANTE se rebate sin evidencia reproducible.

### 2.6 `docs/decisiones.md` (sustituye a los ADR y a los debates)

Una entrada por decisión, de 5 líneas como máximo: **Decisión · Alternativas · Por qué ·
Fuente (enunciado/teoría/resultado)**. Las primeras entradas: área ampliada,
`network_type='drive'`, dirigido o no (`oneway`), pesos (longitud y `travel_time`),
betweenness exacta o con `k`, imputación de `maxspeed`, umbral de "corredor crítico"
(top 5 %), modelo nulo. Este archivo alimenta directamente la sección 3 del artículo.

### 2.7 GitHub

- **`pull_request_template.md`:** Qué cambia (`Cierra #<n>`) · Cómo explicarlo · Criterios
  con su comando · `ejecutar_todo.py` y `check_cifras.py` en verde · Rúbrica que mueve ·
  **Uso de IA** (qué generó, qué revisó el humano, veredicto del juez).
- **`ci.yml`:** en PR a `main`.
  - **Obligatorio (segundos, sin dependencias):** `python scripts/check_cifras.py`.
    Solo lee Markdown y `reports/cifras.json`, así que corre sin instalar osmnx.
  - **Opcional (si sobra 1 h):** instala `requirements.txt` y ejecuta los notebooks
    **desde el `.graphml` guardado**, sin volver a descargar de Overpass, porque la API es
    inestable en CI. Demuestra el criterio "notebook ejecutable de principio a fin". Si
    falla por el entorno, no bloquea el merge.
- Sin Dependabot, sin protección de ramas obligatoria y sin Kanban.

### 2.8 Anclas de cifras (idea tomada del registro canónico de `R0SEWT/InWatch`, simplificada)

El problema que resuelve ya ocurrió en el Hito 1: el informe dice "~2500 nodos" y los
notebooks dan 1 369. Una cifra copiada a mano se desactualiza en cuanto se vuelve a correr
algo, por ejemplo al ampliar el área.

**1. Registrar desde el notebook** (`src/cifras.py`, unas 15 líneas):

```python
import json, pathlib
RUTA = pathlib.Path(__file__).resolve().parents[1] / "reports" / "cifras.json"

def registrar(clave: str, valor, decimales: int | None = None) -> None:
    """Escribe o actualiza una cifra. Es la única forma de que un número entre al artículo."""
    datos = json.loads(RUTA.read_text(encoding="utf-8")) if RUTA.exists() else {}
    datos[clave] = round(valor, decimales) if decimales is not None else valor
    RUTA.parent.mkdir(exist_ok=True)
    RUTA.write_text(json.dumps(datos, indent=1, ensure_ascii=False, sort_keys=True), encoding="utf-8")
```

En el notebook: `registrar("red.nodos", G.number_of_nodes())`,
`registrar("pct.sin_maxspeed", 100 * faltan, 1)`. Las claves van agrupadas por prefijo:
`red.`, `area.`, `pct.`, `corr.`, `error.`, `top.`.

**2. Citar en el texto** con el número visible y el ancla justo al lado:

```markdown
El grafo tiene 7 412 intersecciones <!-- CIFRA: red.nodos = 7412 --> y el 18.0 % de las
aristas no tiene `maxspeed` <!-- CIFRA: pct.sin_maxspeed = 18.0 -->.
```

El ancla es un comentario HTML: no se ve al renderizar el Markdown ni al exportar el
artículo.

**3. Verificar** con `scripts/check_cifras.py`, unas 30 líneas y solo la biblioteca
estándar:
- recorre `docs/articulo/*.md`, `docs/guion*.md` y `README.md`;
- extrae cada `<!-- CIFRA: clave = valor -->` con una regex;
- falla (exit 1) y lista `archivo:línea` si la clave no existe en `reports/cifras.json` o
  si el valor no coincide;
- avisa, sin fallar, de las claves del JSON que no cita ningún documento (posibles cifras
  huérfanas).

**Reglas:**
- `reports/cifras.json` **se versiona**: es lo que el juez y el profesor pueden auditar.
- Nunca se edita a mano; solo lo escribe `registrar()`.
- Si `check_cifras.py` falla después de volver a correr los notebooks, se corrige el
  **texto** y no el JSON: el texto quedó desactualizado.
- `CLAUDE.md` y `AGENTS.md` no citan cifras concretas, porque no están vigilados.
- Qué **no** se copió de InWatch: el hash del script, el `git_commit` de procedencia, la
  política de redondeo por clave y el pre-commit. Para 3 días, con el CI basta.

---

## Fase 3 — Puesta en marcha (confirmar antes de cada acción externa)

1. Trabajar sobre el repo existente; no crear uno nuevo.
2. Commit `chore: organización multiagente del TF` en `feature/0-organizacion` y abrir un PR.
3. Primeros issues para el orquestador, en este orden:
   1. ampliar el área y cumplir el tamaño mínimo;
   2. `src/cifras.py`, `check_cifras.py` y paso de CI; anclar las cifras del README y del
      informe del Hito 1 (corrige el "~2500");
   3. betweenness por tiempo, de aristas y ranking;
   4. métricas globales y modelo nulo;
   5. simulación de cortes;
   6. artículo, secciones 1–8;
   7. guion y video.

## Fase 4 — Verificación

- [ ] `python scripts/ejecutar_todo.py` en verde.
- [ ] `python scripts/check_cifras.py` en verde, con al menos una ancla de prueba.
- [ ] `wc -m AGENTS.md` ≤ 12 000.
- [ ] `CLAUDE.md` empieza con `@AGENTS.md` y no repite reglas.
- [ ] No quedan marcadores `<…>` fuera de las plantillas.
- [ ] Resumen al usuario: qué se creó y qué debe configurar cada integrante para su juez.

## Lecciones que se conservan

- El juez lo ejecuta un humano; el implementador nunca simula el veredicto.
  (`docs/veredicto_y_guion.md` del Hito 1 lo hizo un solo agente y aprobó un grafo que no
  cumplía el tamaño mínimo.)
- El juez no depende de `make` (en Windows suele faltar).
- "Cómo explicarlo en la exposición" en cada PR y veredicto.
- Ninguna cifra a mano.
- Guardar las revisiones en el repo sirve como evidencia del uso responsable de IA.
