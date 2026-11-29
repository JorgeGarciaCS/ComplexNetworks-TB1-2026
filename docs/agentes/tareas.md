# Tareas del TF (Hito 2)

Reemplaza a los issues de GitHub. Cada tarea se hace en una rama local
`feature/T<n>-<slug>` desde `tf/hito2`. La revisa el juez (`/juez T<n> <rama>`) y la integra
un humano cuando está APROBADA. Los criterios deben poder verificarse con un comando o una
salida concreta.

**Estados:** PENDIENTE · EN CURSO · EN REVISIÓN · APROBADA (integrada en `tf/hito2`).

| Tarea | Título | Defiende | Depende de | Rúbrica | Estado |
|---|---|---|---|---|---|
| T0 | Organización multiagente y flujo local | Jose | — | Reproducibilidad | APROBADA (sin ronda de juez, ver T0) |
| T1 | Área ampliada (4 distritos) | Jorge | T0 | Datos | PENDIENTE |
| T2 | Cifras ancladas e informe del Hito 1 | Jorge | T1 | Reproducibilidad | PENDIENTE |
| T3 | Calidad de datos y trazabilidad | Jorge | T1 | Datos | PENDIENTE |
| T4 | Betweenness por longitud y por tiempo | Jose | T1, T3 | Rigor | PENDIENTE |
| T5 | Métricas globales y locales por distrito | Jose | T1 | Rigor | PENDIENTE |
| T6 | Ranking de corredores críticos | Jose | T4 | Interpretación | PENDIENTE |
| T7 | Modelo nulo | Jose | T5 | Rigor | PENDIENTE |
| T8 | Simulación de cortes | Dayana | T4 | Rigor, Interpretación | PENDIENTE |
| T9 | Cartografía del área ampliada | Dayana | T4, T6, T8 | Cartografía | PENDIENTE |
| T10 | Artículo científico | Los tres | T2–T9 | Interpretación, Comunicación | PENDIENTE |
| T11 | Reproducibilidad final | Jorge | T1–T9 | Reproducibilidad | PENDIENTE |
| T12 | Guion, video y exposición | Los tres | T10 | Comunicación | PENDIENTE |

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

## T1. Área ampliada (4 distritos)
- [ ] `01` descarga Miraflores, San Isidro, Surquillo y Barranco con `simplify=True` y
      guarda el grafo en `data/`.
- [ ] Un `assert` en `01` comprueba ≥ 3 000 nodos y ≥ 6 000 aristas.
- [ ] Cada nodo lleva el atributo `distrito`, para comparar por distrito.
- [ ] `02`–`06` corren sobre el grafo nuevo (`python scripts/ejecutar_todo.py` en verde).
- [ ] Se registran `red.nodos`, `red.aristas` y `area.km2`, en total y por distrito.
- [ ] D1 de `docs/decisiones.md` confirma el resultado del `assert`.

## T2. Cifras ancladas e informe del Hito 1
- [ ] Los notebooks registran con `registrar()` toda cifra que se cite.
- [ ] El "~2500 nodos" del informe del Hito 1 se corrige o se marca como superado, sin
      cifras a mano en documentos vigilados.
- [ ] `python scripts/check_cifras.py` en verde, con al menos una ancla real.

## T3. Calidad de datos y trazabilidad
- [ ] Se registra el % de faltantes en `maxspeed`, `lanes` y `name` (`pct.*`).
- [ ] Se explica el efecto de `simplify=True`: nodos antes y después.
- [ ] Se registran la fecha de descarga, la consulta (los 4 lugares) y las versiones de
      osmnx y networkx.
- [ ] Se añade `travel_time` a las aristas y se revisa la imputación de velocidad (D6).
- [ ] `data/MANIFEST.sha256` se genera con `ejecutar_todo.py`.

## T4. Betweenness por longitud y por tiempo
- [ ] Betweenness de nodos y de aristas con `weight='length'` y con `weight='travel_time'`.
- [ ] Se declara si es exacta o aproximada. Si se aproxima, se dan `k`, `seed=42` y el error
      (`error.*`), y se cierra D5.
- [ ] Correlación entre los dos rankings (Spearman, `corr.*`).

## T5. Métricas globales y locales por distrito
- [ ] Circuity, eficiencia global, clustering, closeness, PageRank y diámetro, calculados
      para la red conjunta y para cada distrito.
- [ ] Las métricas que dependen de la escala se normalizan por km² o por $N$.
- [ ] Tabla comparativa por distrito y cierre de D3 (dirigido o no dirigido).

## T6. Ranking de corredores críticos
- [ ] Tabla del top 5 % de nodos y de aristas, con nombre de vía, `highway` y distrito.
- [ ] % del top que es arterial (`primary`, `secondary`, `trunk`), en `top.*`.
- [ ] Sensibilidad del ranking con el top 1 % y el top 10 % (D7).

## T7. Modelo nulo
- [ ] Se elige el modelo nulo y se justifica (cierre de D8).
- [ ] Las métricas de T5 se comparan contra el nulo, con varias realizaciones y `seed=42`
      (`nulo.*`).

## T8. Simulación de cortes
- [ ] Cortes aleatorios (varias repeticiones) frente a cortes dirigidos por betweenness.
- [ ] Curva de eficiencia global y de componente gigante según la fracción removida.
- [ ] Se registra en `cortes.*` la fracción a la que la eficiencia cae a la mitad, en cada
      estrategia.

## T9. Cartografía del área ampliada
- [ ] Al menos 3 mapas en EPSG:32718, con escala, norte y leyenda.
- [ ] Mapa de corredores críticos (T6), mapa comparativo por distrito y mapa de cortes (T8).

## T10. Artículo científico
- [ ] Resumen de 200 a 250 palabras, secciones 1–8 y anexo en `docs/articulo/`.
- [ ] Toda cifra está anclada y `check_cifras.py` está en verde.
- [ ] Referencias en APA 7, incluida la atribución a OpenStreetMap y el hash del grafo.
- [ ] La interpretación habla de flujo potencial, no de tráfico (AGENTS §3.9).

## T11. Reproducibilidad final
- [ ] `requirements.txt` fijado con versiones exactas (osmnx 2.1.1).
- [ ] `README.md` explica la instalación, la ejecución y la estructura.
- [ ] `python scripts/ejecutar_todo.py` en verde en un entorno virtual limpio.

## T12. Guion, video y exposición
- [ ] `docs/guion.md` con tiempos y responsable de cada parte, y con las cifras ancladas.
- [ ] Video de 10 min grabado; enlace en el README.
