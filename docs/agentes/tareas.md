# Tareas del TF (Hito 2)

Reemplaza a los issues de GitHub. Las tareas se agrupan en **bloques**: cada bloque se hace en
una rama local `feature/<bloque>-<slug>` desde `tf/hito2`, lo revisa el juez en **una ronda**
(`/juez <bloque> <rama>`, sin ejecutar notebooks) y lo integra un humano. La ronda 2 solo
existe si hubo BLOQUEANTES. Los criterios deben poder verificarse con un comando o una salida
concreta.

| Bloque | Tareas | Rama sugerida | Juez |
|---|---|---|---|
| T0 | T0 | `feature/T0-organizacion` | Sin ronda (solo organización) |
| T1 | T1 | `feature/T1-area-ampliada` | Ronda individual (antes de los bloques) |
| A | T2, T3 | `feature/A-datos` | 1 ronda |
| B | T4, T5, T6, T7, T8 | `feature/B-analisis` | 1 ronda |
| C | T9, T10 | `feature/C-mapas-articulo` | 1 ronda |
| — | T11, T12 | `tf/hito2` | Sin juez: los verifica el equipo (corrida completa desde `01`, entrega) |

Los criterios se verificaron contra el enunciado (`docs/enunciado/enunciado.md`)
el 29/11/2026. Cuando un criterio va más allá del enunciado, se indica.

**Estados:** PENDIENTE · EN CURSO · EN REVISIÓN · APROBADA (integrada en `tf/hito2`).

| Tarea | Título | Defiende | Depende de | Rúbrica | Estado |
|---|---|---|---|---|---|
| T0 | Organización multiagente y flujo local | Jose | — | Reproducibilidad | APROBADA (sin ronda de juez, ver T0) |
| T1 | Área ampliada (4 distritos) y respaldo offline | Jorge | T0 | Datos | APROBADA (ronda 2) |
| T2 | Cifras ancladas e informe del Hito 1 | Jorge | T1 | Reproducibilidad | APROBADA (bloque A, ronda 2) |
| T3 | Calidad de datos, POIs y trazabilidad | Jorge | T1 | Datos | APROBADA (bloque A, ronda 2) |
| T4 | Betweenness por longitud y por tiempo | Jose | T1, T3 | Rigor | APROBADA (bloque B, con menores) |
| T5 | Métricas globales y locales por distrito | Jose | T1, T3 | Rigor | APROBADA (bloque B, con menores) |
| T6 | Ranking y contraste de corredores críticos | Jose | T4 | Interpretación | APROBADA (bloque B, con menores) |
| T7 | Modelo nulo | Jose | T5 | Rigor | APROBADA (bloque B, con menores) |
| T8 | Simulación de cortes y puntos de falla | Dayana | T4, T5 | Rigor, Interpretación | APROBADA (bloque B, con menores) |
| T9 | Cartografía del área ampliada | Dayana | T4, T5, T6, T8 | Cartografía | APROBADA (bloque C, con menores) |
| T10 | Artículo científico | Los tres | T2–T9 | Interpretación, Comunicación | APROBADA (bloque C, con menores) |
| T11 | Reproducibilidad final y cierre técnico | Jorge | T1–T10 | Reproducibilidad | HECHA (verificada en clon limpio, sin juez) |
| T12 | Diapositivas, guion, video y entrega | Los tres | T10, T11 | Comunicación | EN CURSO |

---

## T0. Organización multiagente y flujo local
> Integrada sin ronda de juez el 29/11/2026, por decisión de Jose: solo organiza el repo, no toca datos, cifras ni contenido evaluable. El juez se estrena en T1.
- [ ] Existen `AGENTS.md` (≤ 12 000 caracteres, `wc -m AGENTS.md`) y `CLAUDE.md` (empieza
      con `@AGENTS.md`).
- [ ] Existen el rol, la skill y el workflow del juez en `.agents/`, con el flujo local y sin
      push.
- [ ] `python scripts/check_cifras.py --autoprueba` y `python scripts/check_cifras.py` en
      verde.
- [ ] `docs/decisiones.md` tiene las decisiones de la Fase 0 (área, juez, cortes).

## T1. Área ampliada (4 distritos) y respaldo offline
- [ ] `01` descarga la red conjunta continua de Miraflores, San Isidro, Surquillo y Barranco
      (sin cortar vías en fronteras interdistritales) con `simplify=True` y la guarda en `data/`
      (`.graphml` y `.gpkg`). Una llamada idéntica con `simplify=False`, sobre la misma caché
      de Overpass, registra el conteo previo (`red.nodos_sin_simplificar`,
      `red.aristas_sin_simplificar`). Queda documentado en D1b.
- [ ] `01` descarga y guarda en `data/` (`.gpkg`) los polígonos de los 4 distritos y la capa
      de POIs atractores de los 4 distritos, de modo que `02`–`06` lean solo desde disco y no
      consulten Overpass ni Nominatim en vivo.
- [ ] Un `assert` en `01` comprueba ≥ 3 000 nodos y ≥ 6 000 aristas (mínimo del enunciado), y
      ≤ 60 000 nodos (máximo recomendado por el enunciado).
- [ ] Cada nodo lleva el atributo `distrito` (asignado por join espacial en `EPSG:32718`),
      para comparar por distrito.
- [ ] `02`–`06` corren sobre el grafo nuevo (`python scripts/ejecutar_todo.py --desde 02` en
      verde sin acceso a Overpass/Nominatim).
- [ ] Se registran `red.nodos`, `red.aristas` y `area.km2`, en total y por distrito.
- [ ] D1 de `docs/decisiones.md` confirma el resultado del `assert`.

## T2. Cifras ancladas e informe del Hito 1
- [ ] Los notebooks registran con `registrar()` toda cifra que se cite.
- [ ] El "~2500 nodos" del informe del Hito 1 se corrige o se marca como superado, sin
      cifras a mano en documentos vigilados.
- [ ] `python scripts/check_cifras.py` en verde, con al menos una ancla real.

## T3. Calidad de datos, POIs y trazabilidad
- [ ] Se registra el % de faltantes en `maxspeed`, `lanes` y `name` (`pct.*`), en total y
      desglosado por distrito.
- [ ] Se explica cuantitativamente el efecto de `simplify=True`: nodos y aristas antes y
      después, y porcentaje de reducción.
- [ ] En `03`, los POIs de los 4 distritos se proyectan a `EPSG:32718` **antes** de calcular
      centroides (sin `UserWarning` de CRS geográfico) y se registran conteos de POIs y nodos
      atractores (`red.pois*`).
- [ ] Se documenta y aplica el tratamiento de componentes desconectados (`WCC` y `SCC`) en la
      limpieza del grafo (decisión registrada en `docs/decisiones.md`).
- [ ] Se añade `travel_time` a las aristas (manejando valores tipo lista o texto en
      `maxspeed`) y se cierra la revisión de imputación de velocidad (D6).
- [ ] Se guardan y registran la fecha de descarga, las consultas exactas (grafo, polígonos y
      POIs de los 4 distritos) y las versiones de `osmnx`, `networkx`, `geopandas`, `numpy`,
      `matplotlib`, `shapely` y `rtree` (p. ej. en `data/metadata_descarga.json`).
- [ ] `data/MANIFEST.sha256` se genera con `ejecutar_todo.py` y cubre **solo los datos crudos
      que produce `01`**: el grafo descargado, los polígonos y los POIs. Es "el hash del grafo
      utilizado" que pide el Anexo 8. Los `.graphml` derivados (`_proj`, `_poi`,
      `_centralities`) no entran, porque se regeneran en cada corrida. Esto requiere ajustar
      `escribir_manifest()` en `scripts/ejecutar_todo.py`.

## T4. Betweenness por longitud y por tiempo
- [ ] Betweenness de nodos y de aristas con `weight='length'` y con `weight='travel_time'`.
- [ ] Se declara si es exacta o aproximada. Si se aproxima, se dan `k`, `seed=42` y el error
      frente a la exacta en una muestra (`error.*`), y se cierra D5.
- [ ] Correlación entre los rankings por longitud y por tiempo (Spearman, `corr.*`), tanto
      para nodos como para aristas.

## T5. Métricas globales y locales por distrito
- [ ] Métricas globales para la red conjunta y para cada distrito: grado medio, densidad de
      intersecciones por km² (usando `street_count`, no `G.degree() > 2`), longitud total y
      densidad vial (km/km²), circuity, eficiencia global, diámetro (topológico y métrico) y
      número de componentes (`WCC`/`SCC`, tamaño del componente gigante).
- [ ] Métricas locales para la red conjunta y por distrito: distribución de grado $P(k)$ con
      histograma, coeficiente de agrupamiento (clustering), centralidad de grado, closeness y
      PageRank.
- [ ] Todas las métricas que dependen de la escala se normalizan por km² o por $N$.
- [ ] Tabla comparativa por distrito y cierre de D3 (criterio dirigido/no dirigido y fórmula
      exacta de eficiencia global sobre `MultiDiGraph`, consistente con T8).

## T6. Ranking y contraste de corredores críticos
- [ ] Tabla del top 5 % de nodos y de aristas, con nombre de vía, `highway`, distrito y
      `poi_count`.
- [ ] Contraste explícito entre betweenness de nodos y betweenness de aristas (coincidencia y
      discrepancias entre intersecciones críticas y segmentos críticos).
- [ ] % del top que corresponde a vías arteriales (`trunk`, `primary`, `secondary` y sus
      `*_link`, manejando etiquetas tipo lista en `highway`), registrado en `top.*`.
- [ ] Análisis de relación entre corredores/intersecciones críticas y concentración de POIs
      atractores (`poi_count`).
- [ ] Sensibilidad del ranking con el top 1 % y el top 10 % (D7).

## T7. Modelo nulo
- [ ] Se elige el modelo nulo y se justifica (cierre de D8). El enunciado sugiere una grilla
      regular o un grafo aleatorio espacial. Si el modelo es estocástico, se corren $R$
      realizaciones con `seed=42` y se reporta la media y la desviación estándar (`nulo.*`).
      El objetivo es $R = 30$; si el tiempo de cómputo no alcanza, se declara el $R$ usado y
      por qué. Si se usa una grilla, se aclara que es determinista.
- [ ] Las métricas estructurales de T5 (grado, clustering, circuity/eficiencia, diámetro) se
      comparan cuantitativamente contra el modelo nulo.

## T8. Simulación de cortes y puntos de falla
- [ ] Se cierra D9 precisando unidad removida (nodos o aristas) y modalidad de ataque dirigido
      (estático o recalculado), usando la misma definición de eficiencia global que T5.
- [ ] Cortes aleatorios ($R$ repeticiones, `seed=42`) frente a cortes dirigidos por
      betweenness. El objetivo es $R = 30$; si el tiempo de cómputo no alcanza, se declara el
      $R$ usado. Si la eficiencia global exacta es muy costosa en cada paso, se estima con
      una muestra fija de orígenes (`seed=42`), declarando el tamaño de la muestra y su error
      frente a la exacta, como en la betweenness (AGENTS §3.6).
- [ ] Curvas de degradación de eficiencia global y de componente gigante según la fracción
      removida, **con medidas de dispersión** (media ± DE o IC 95 %) en los cortes aleatorios.
- [ ] Identificación de puntos únicos de falla (puentes / puntos de articulación) asociados a
      barreras físicas del área de estudio.
- [ ] Comparación de la resiliencia entre los 4 distritos.
- [ ] Se registra en `cortes.*` la fracción a la que la eficiencia cae a la mitad (y su
      dispersión en aleatorio) en cada estrategia.

## T9. Cartografía del área ampliada
- [ ] Al menos 3 mapas en `EPSG:32718`, con límites distritales, barra de escala, flecha de
      norte, leyenda y paleta adecuada.
- [ ] Mapa de corredores críticos por **aristas** (contrastando `length` vs `travel_time` y
      vías arteriales `highway` de T6), mapa comparativo por distrito (T5) y mapa de cortes y
      puntos críticos/puentes (T8), integrando visualmente la capa de POIs en al menos uno de
      los mapas (o en un 4.º mapa dedicado).

## T10. Artículo científico
- [ ] Estructura completa de la plantilla del Anexo del enunciado en `docs/articulo/`:
      título, autores, resumen de 200 a 250 palabras (verificado por conteo), 3 a 5 palabras
      clave y secciones 1–8 (1 Introducción · 2 Marco teórico · 3 Metodología, con 3.1 a 3.4 ·
      4 Resultados · 5 Discusión · 6 Conclusiones · 7 Referencias · 8 Anexos).
- [ ] Sección 1 conecta el estudio con las teorías del curso (*small-world*, *scale-free*,
      grafos planares y espaciales, percolación, resiliencia) y fija el objetivo general y los
      específicos.
- [ ] Sección 2 explica las particularidades de las redes espaciales (restricción planar,
      costo de las aristas, ausencia de hubs) e incluye una revisión breve de trabajos
      previos.
- [ ] Sección 3.2 justifica si el grafo es dirigido o no respecto a `oneway`, y el criterio de
      ponderación.
- [ ] Sección 5 (Discusión) aborda el equipamiento urbano (POIs), las barreras físicas (p. ej.
      Vía Expresa, Quebrada de Armendáriz, acantilado de la Costa Verde), la completitud de
      OSM, la sensibilidad a los parámetros y los **efectos de borde** del recorte de 4
      distritos.
- [ ] Sección 6 incluye implicancias para la planificación urbana y trabajos futuros.
- [ ] Cada figura y tabla se cita y se comenta en el texto (rúbrica: coherencia entre figura y
      texto).
- [ ] La interpretación habla de flujo potencial, nunca de tráfico real observado (AGENTS §3.9).
- [ ] Toda cifra está anclada y `python scripts/check_cifras.py` está en verde.
- [ ] Referencias en APA 7, incluida la atribución obligatoria a OpenStreetMap y sus
      contribuyentes, y Anexo 8 con consulta exacta, fecha, versiones y hash SHA-256 del grafo.
- [ ] Artículo compilado y exportado en formato entregable final (PDF) con figuras y tablas
      legibles.

## T11. Reproducibilidad final y cierre técnico
- [ ] `requirements.txt` fijado con versiones exactas (`osmnx==2.1.1`, `networkx`, `geopandas`,
      `numpy`, `matplotlib`, `shapely`, `rtree`, `nbformat`, `nbclient`, `pyogrio`).
- [ ] `README.md` explica la instalación, incluido `python3-rtree`, que el enunciado marca como
      requisito de sistema: en Linux, con el gestor de paquetes; en Windows, la rueda de
      `pip install rtree` ya trae la biblioteca. También explica la ejecución (`--desde 02`
      sobre los datos congelados) y la estructura del proyecto.
- [ ] `python scripts/ejecutar_todo.py --desde 02` y `python scripts/check_cifras.py` pasan en
      verde en un entorno virtual limpio sin modificar `data/MANIFEST.sha256` ni romper anclas.
- [ ] `python scripts/ejecutar_todo.py` desde `01` pasa al menos una vez antes de entregar.
      El enunciado pide un "notebook ejecutable de principio a fin" y penaliza el código que
      solo funciona en la máquina de un integrante. Si la descarga cambia los datos, se
      vuelven a correr los análisis.
- [x] Autoría en Git: por decisión del equipo (29/11/2026), los commits del Hito 2 los hace
      solo Jose; Jorge y Dayana defienden su parte en la exposición. Cierra H2 (T1, A) y H4 (B, C).

## T12. Diapositivas, guion, video y entrega
- [ ] Diapositivas de exposición listas con los mapas en alta resolución, tablas clave y
      conclusiones.
- [x] `docs/guion_video.md`: guion del video con tiempos (10 min), responsable y acciones en
      pantalla, con cifras ancladas y `check_cifras.py` en verde.
- [ ] `docs/guion_exposicion.md`: guion de la exposición (hoy **borrador**), que se ajusta al
      PPT de Dayana; incluye las preguntas probables con su respuesta.
- [ ] Video de 10 min grabado; enlace añadido en el `README.md`.
- [ ] Lista de preguntas probables con su respuesta, para la exposición (rúbrica: respuesta a
      preguntas).
- [ ] PR final `tf/hito2 → main` integrado con plantilla completa (tabla de veredictos y uso de
      IA), tag `tf-v1` creado y acceso al repositorio verificado para el docente.
