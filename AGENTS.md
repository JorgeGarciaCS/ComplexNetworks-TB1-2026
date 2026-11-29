# AGENTS.md: Trabajo Final de Complex Networks (Hito 2)

Fuente única de verdad para todos los agentes (Claude Code, Antigravity) y para el equipo.
Si algo de aquí choca con otro archivo, manda este. Si choca con el enunciado del curso,
manda el enunciado y se corrige este archivo. El enunciado está en
`docs/enunciado/Proyecto_Final_Redes_Complejas_OpenStreetMap.docx`, con una copia en texto en
`docs/enunciado/enunciado.md` que los agentes leen primero; ante una duda, manda el `.docx`.

## 1. Qué es

- **Curso:** Complex Networks (1ACC0202), UPC 2026-2. Profesor: Andrés Gibu.
- **Entregable:** Trabajo Final opción 2, Hito 2 (EB1): artículo científico completo,
  exposición y video de 10 min. Vence el **30/11/2026 a las 19:00 (Lima)**, con 2 intentos.
- **Tema:** 2. Centralidad y corredores críticos de la red vial.
- **Área:** Miraflores, San Isidro, Surquillo y Barranco (Lima), `network_type='drive'`,
  EPSG:32718. El análisis se hace sobre la red conjunta **y** se comparan los cuatro distritos
  entre sí.
- **Pregunta de investigación:** ¿qué intersecciones y segmentos concentran el flujo
  potencial y cuánto coinciden con las vías arteriales de OSM?
- **Equipo y qué defiende cada uno:**
  - Jorge: datos (área ampliada, descarga, calidad y faltantes).
  - Jose Villanueva: centralidad (betweenness, métricas globales y locales, modelo nulo).
  - Dayana Gomez: robustez y cartografía (simulación de cortes y mapas).
  - Artículo y video: entre los tres; cada uno escribe y presenta su parte.
- **Rúbrica:** Datos 15 % · Rigor de red 30 % · Cartografía 15 % · Interpretación 20 % ·
  Reproducibilidad 10 % · Comunicación 10 %.

## 2. Pipeline

Cada notebook lee del disco lo que produjo el anterior y se ejecuta con el directorio de
trabajo en `notebooks/`. Los notebooks son la fuente: los `scripts/generar_nb_fase*.py` son el
histórico del Hito 1 y ya no se mantienen. Las rutas, los distritos, el CRS y la semilla
están en `src/config.py`. **Solo `01` consulta OSM**; los demás leen únicamente de `data/`.

Archivos en `data/` con prefijo `lima4_`; tablas en `reports/`.

| Notebook | Lee | Escribe | Qué hace |
|---|---|---|---|
| `01_descarga_osm` | OSM | `drive.graphml`/`.gpkg`, `distritos.gpkg`, `pois.gpkg`, `metadata_descarga.json` | Descarga (unión de los 4 distritos, `simplify=True`), `assert` de tamaño, fecha, consultas y versiones |
| `02_limpieza_y_proyeccion` | `drive.graphml`, `distritos.gpkg` | `drive_proj.graphml` | EPSG:32718, `distrito`, faltantes, sin `busway` (D12), SCC gigante (D10), `travel_time` (D6) |
| `03_capas_poi` | `drive_proj`, `pois.gpkg` | `drive_poi.graphml` | POI por categoría y `poi_count` |
| `04_eda_metricas_globales` | `drive_poi`, `distritos.gpkg` | `tabla_distritos.csv` | Métricas globales y locales por distrito (T5) |
| `05_centralidades_corredores` | `drive_poi` | `drive_centralities.graphml`, `top5_*.csv` | Betweenness exacta de nodos y aristas por longitud y tiempo, ranking y contrastes (T4, T6) |
| `07_modelo_nulo` | `drive_poi`, `distritos.gpkg` | `modelo_nulo.csv` | Grilla y grafo aleatorio espacial (T7) |
| `08_cortes` | `drive_centralities` | `curvas_cortes.csv`, `puentes.csv`, `resiliencia_distritos.csv` | Cortes aleatorios y dirigidos, puentes (T8) |
| `09_cartografia` | `drive_centralities`, `distritos.gpkg`, `pois.gpkg`, `reports/*.csv` | `docs/img/mapa1`–`mapa4` | 4 mapas con escala, norte y leyenda (T9) |

Un notebook nuevo va con el número siguiente y se añade a esta tabla. Cuando un notebook
repite lógica, esa lógica pasa a `src/` (`config.py`, `cifras.py`, `redes.py`).

## 3. Restricciones no negociables

Salen del enunciado. El juez las revisa una por una.

1. El grafo tiene **≥ 3 000 nodos y ≥ 6 000 aristas**, y lo comprueba un `assert` en `01`.
2. Todo cálculo de distancia, área o densidad se hace en **EPSG:32718**, nunca en grados.
3. Se usa `simplify=True` y se explica su efecto sobre el número de nodos.
4. Se reporta el **% de faltantes** en `maxspeed`, `lanes` y `name`, y cómo se trató.
5. Las métricas que dependen de la escala se **normalizan** por km² o por número de nodos.
6. Si la betweenness es aproximada, se declaran `k` y el error; si es exacta, se dice.
7. La semilla es fija (`RANDOM_SEED = 42`) y se registran la fecha de descarga, la consulta
   y las versiones de las bibliotecas.
8. **Ninguna cifra se escribe a mano.** Todo número del artículo, del README o del guion sale
   de `reports/cifras.json` y lleva al lado su ancla `<!-- CIFRA: clave = valor -->`.
   `python scripts/check_cifras.py` falla si alguna no coincide. Ver §9.
9. No se afirma nada sobre el **flujo vehicular real** (no hay datos de aforo). La
   betweenness mide *flujo potencial* sobre caminos más cortos, no tráfico.
10. Los mapas llevan **escala, norte y leyenda**.
11. El anexo atribuye los datos a **OpenStreetMap y a sus contribuyentes**, en APA, e incluye
    el hash del grafo usado (`data/MANIFEST.sha256`).

## 4. Git

Se trabaja **en local** y hay **un solo PR al final**.

- **Rama de integración:** `tf/hito2`, creada desde `main`. Es lo único que se sube a GitHub,
  al final.
- **Una rama local por bloque de tareas:** `feature/<bloque>-<slug>`, creada desde
  `tf/hito2`. Los bloques (`A` datos, `B` análisis, `C` mapas y artículo) y sus tareas están
  en `docs/agentes/tareas.md`, que reemplaza a los issues. T1 se revisó sola.
- **Ciclo de cada bloque** (sin push):
  1. El implementador trabaja en la rama del bloque, ejecuta los notebooks afectados y
     commitea todo **con las salidas de los notebooks**, que son la evidencia del juez.
  2. Un humano ejecuta `/juez <bloque> feature/<bloque>-<slug>` en Antigravity. El juez **no
     ejecuta notebooks**: verifica con `scripts/verificar_sin_ejecutar.py` y
     `scripts/check_cifras.py`, lee las salidas commiteadas y commitea su veredicto **en la
     misma rama**, en `docs/agentes/revisiones/<bloque>/ronda-<k>.md`.
  3. **Una ronda por bloque.** Si hay BLOQUEANTES, el implementador responde con la skill
     `responder-revision` y la ronda 2 revisa solo esos hallazgos. Si solo hay MENORES
     (APROBADO CON MENORES), el implementador los corrige y no hay otra ronda.
  4. Con APROBADO, o con los menores corregidos, un humano integra la rama:
     `git switch tf/hito2` y luego `git merge --no-ff feature/<bloque>-<slug>`.
- **Corrida completa:** como el juez no ejecuta, un humano corre `ejecutar_todo.py` desde `01`
  una vez antes de entregar (T11).
- **No se trabaja en paralelo en la misma carpeta.** El juez cambia de rama en el mismo
  checkout, así que el implementador no toca nada mientras el juez revisa.
- **PR final:** `git push -u origin tf/hito2` y se abre un único PR `tf/hito2 → main` con la
  plantilla completa. La tabla de tareas y veredictos de la plantilla es la evidencia del uso
  responsable de IA. Tras el merge se crea el tag `tf-v1`.
- **Commits:** convencionales, en imperativo y en español:
  `feat(centralidad): agrega betweenness por tiempo`. Los 3 integrantes deben tener commits
  propios con su identidad de git real: cada uno commitea la parte que defiende.
- `data/` se versiona: el enunciado exige guardar el grafo descargado.

## 5. Roles

| Rol | Quién | Hace | No hace |
|---|---|---|---|
| Orquestador | El equipo humano, con apoyo de Claude | Mantiene `docs/agentes/tareas.md` con criterios verificables y decide los empates tras la ronda 2 | Implementar |
| Implementador | Claude Code (`CLAUDE.md`) | Rama del bloque, notebooks ejecutados, texto y commits | Aprobarse, editar veredictos, integrar en `tf/hito2` |
| Juez | Antigravity / Gemini (`.agents/`), lo invoca un humano | Revisa la rama del bloque sin ejecutar notebooks y commitea el veredicto | Implementar o corregir |
| Equipo humano | Jorge, Jose y Dayana | Integra las ramas aprobadas, hace la corrida completa final, abre el PR y defiende en la exposición | Integrar con un BLOQUEANTE abierto |

Nadie se aprueba a sí mismo, y lo que no trae evidencia (salida de celda, comando, cita del
enunciado) no cuenta. Ningún agente simula el veredicto de otro.

## 6. Definición de "hecho" del TF

- [ ] Grafo ampliado (4 distritos) que cumple el tamaño mínimo, con métricas comparadas por
      distrito.
- [ ] Betweenness de nodos y de aristas, ponderada por **longitud** y por **tiempo de viaje**.
- [ ] Ranking (tabla) de intersecciones y segmentos críticos (top 5 %) contrastado con el
      `highway` arterial.
- [ ] Métricas globales y locales: circuity, eficiencia global, clustering, closeness,
      PageRank y diámetro.
- [ ] Comparación contra un modelo nulo (grilla o grafo aleatorio espacial).
- [ ] Simulación de cortes: aleatorios frente a dirigidos por centralidad, con su curva de
      eficiencia o de componente gigante.
- [ ] Artículo completo en `docs/articulo/`: resumen de 200 a 250 palabras, secciones 1–8 y
      APA.
- [ ] Al menos 3 mapas del área ampliada.
- [ ] Guion, video de 10 min y exposición.
- [ ] `python scripts/ejecutar_todo.py` termina sin error en una máquina limpia.
- [ ] `python scripts/check_cifras.py` en verde.

## 7. Comandos

El entorno se gestiona con **uv** en `.venv/`. En los comandos de abajo, `python` es el del
venv. En Windows se llama directamente a `.venv\Scripts\python.exe` (en PowerShell,
`activate` suele fallar por la `ExecutionPolicy`); en Linux, `.venv/bin/python`.

```
uv venv --python 3.13 .venv
uv pip install -r requirements.txt
python scripts/ejecutar_todo.py            # 01 → último; falla si alguno falla
python scripts/ejecutar_todo.py --desde 02 # sin consultar OSM: usa los datos de data/
python scripts/check_cifras.py             # anclas del texto contra reports/cifras.json
python scripts/check_cifras.py --autoprueba
python scripts/verificar_sin_ejecutar.py   # para el juez: notebooks ejecutados y hashes, sin kernel
```

## 8. Estilo

- Todo en español: texto, comentarios, nombres de cifras y commits.
- Cada decisión metodológica no obvia se anota en `docs/decisiones.md`, que alimenta la
  sección de metodología del artículo.
- El uso de IA se declara en cada veredicto y en el PR final (sección "Uso de IA" de la
  plantilla).
- Las referencias se citan en APA 7. No se inventan referencias: si no se puede verificar, no
  se cita.
- La teoría se cita con la notación del curso (`docs/course-knowledge.md`): $N$, $L$,
  $\langle k \rangle$, $C$, $d$.

## 9. Cifras: registro y anclas

1. **Registrar desde el notebook**, nunca a mano:
   ```python
   import sys; sys.path.insert(0, "..")
   from src.cifras import registrar
   registrar("red.nodos", G.number_of_nodes())
   registrar("pct.sin_maxspeed", 100 * faltan, 1)
   ```
   Las claves se agrupan por prefijo: `red.`, `area.`, `pct.`, `corr.`, `error.`, `top.`,
   `nulo.`, `cortes.`. Para un solo distrito se añade su sufijo:
   `red.nodos.miraflores`.
2. **Citar en el texto** con el número visible y el ancla al lado:
   `El grafo tiene 7 412 intersecciones <!-- CIFRA: red.nodos = 7412 -->.`
3. **Verificar** con `python scripts/check_cifras.py`. Recorre `docs/articulo/NN-*.md`,
   `docs/guion*.md` y `README.md`.

Reglas:

- `reports/cifras.json` se versiona y **solo lo escribe `registrar()`**.
- Si el check falla después de volver a correr los notebooks, se corrige el **texto**, no el
  JSON.
- `AGENTS.md` y `CLAUDE.md` no citan cifras de resultados, porque no están vigilados.
- **Qué es una cifra:** todo resultado medido o calculado, y los parámetros registrados ($R$,
  $S$), además del hash, la fecha de los datos y las versiones (`datos.*`, `version.*`, que
  registra `ejecutar_todo.py`). **No** son cifras los identificadores (EPSG:32718), los años
  y páginas de las referencias, la numeración de secciones, figuras y tablas, ni las
  constantes de método fijadas en `docs/decisiones.md` (umbrales top 1, 5 y 10 %, fracciones de corte simuladas, `seed = 42`, buffer de 500 m).
