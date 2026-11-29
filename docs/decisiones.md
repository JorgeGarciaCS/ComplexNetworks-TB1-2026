# Registro de decisiones metodológicas

Cada entrada ocupa 5 líneas como máximo: **Decisión · Alternativas · Por qué · Fuente**
(enunciado, teoría o resultado). Si falta algo, la entrada queda como **PENDIENTE** y se
cierra en el PR que la resuelve. Este archivo alimenta la sección de metodología del
artículo. No se citan cifras de resultados aquí: van ancladas en el artículo.

---

### D1. Área ampliada: Miraflores, San Isidro, Surquillo y Barranco
- **Decisión:** red conjunta de los 4 distritos contiguos, más una comparación de métricas
  por distrito.
- **Alternativas:** Miraflores + San Isidro + Surquillo, o Miraflores + Barranco + Surquillo.
- **Por qué:** Miraflores solo no llega al tamaño mínimo. Con 4 distritos se supera con
  margen y se pueden contrastar tramas distintas (financiera, residencial, mixta).
- **Fuente:** enunciado (≥ 3 000 nodos, ≥ 6 000 aristas, máximo recomendado 60 000 nodos) y
  decisión del equipo del 28/11/2026. **Confirmado (T1):** el `assert` de `01` pasa. Las
  cifras están en `reports/cifras.json` (`red.nodos`, `red.aristas`, `*.<distrito>`).
- **Cómo se descarga:** una sola consulta sobre la unión de los 4 polígonos (no distrito por
  distrito), para no cortar las vías en las fronteras internas. Cada nodo recibe su
  `distrito` por join espacial en EPSG:32718; los pocos que caen fuera de todo polígono
  toman el más cercano. Las aristas cuentan en el distrito de su nodo de origen.

### D1b. Simplificación: `simplify=True`, y `simplify=False` solo para medir
- **Decisión:** el grafo del análisis sale de `graph_from_polygon(..., simplify=True)`. Una
  segunda llamada idéntica con `simplify=False` sirve solo para registrar el conteo sin
  simplificar (`red.*_sin_simplificar`). Las dos comparten la respuesta de Overpass en caché.
- **Alternativa descartada:** `simplify=False` seguido de `ox.simplify_graph(G)` (primera
  versión de T1). **No equivale** a `simplify=True`: OSMnx simplifica el grafo con buffer de
  500 m *antes* de recortarlo al polígono, mientras que simplificar después del recorte deja
  nodos de geometría espurios en el borde y pierde intersecciones reales del perímetro.
- **Fuente:** enunciado ("usar simplify=True y explicar el efecto…"), código de
  `ox.graph.graph_from_polygon` en osmnx 2.1.1 y veredicto T1 ronda 1 (H1).

### D2. `network_type='drive'`
- **Decisión:** red vehicular.
- **Alternativas:** `walk`, `bike`, `all`.
- **Por qué:** los corredores críticos del tema 2 se definen sobre el flujo vehicular, con
  sentidos (`oneway`) y jerarquía vial.
- **Fuente:** Hito 1 y enunciado (tema 2).

### D3. Grafo dirigido o no dirigido
- **PENDIENTE.** El Hito 1 trabajó con el `MultiDiGraph` de OSMnx (respeta `oneway`). Falta
  decidir qué métricas se calculan sobre la versión no dirigida (clustering, por ejemplo) y
  justificarlo.

### D4. Pesos: longitud y tiempo de viaje
- **Decisión:** la betweenness se calcula dos veces, con `weight='length'` y con
  `weight='travel_time'`, y se comparan los rankings.
- **Alternativas:** sin peso (topológica) o solo la longitud (lo que hizo el Hito 1).
- **Por qué:** el tiempo refleja la jerarquía vial (avenidas más rápidas) y la longitud, la
  geometría. Si los dos rankings coinciden, el resultado es más robusto.
- **Fuente:** definición de "hecho" (AGENTS §6).

### D5. Betweenness exacta o aproximada
- **PENDIENTE.** Depende del tamaño del grafo ampliado y del tiempo de cómputo. Si se
  aproxima, hay que declarar `k`, `seed=42` y el error frente a la exacta en una muestra
  (AGENTS §3.6).

### D6. Velocidad y tiempo de viaje (cerrada en el bloque A)
- **Decisión:** `ox.add_edge_speeds` imputa `speed_kph` en las aristas sin `maxspeed` con la
  **media observada** del mismo tipo de vía (`highway`), o la media global si el tipo no
  tiene ningún dato; `ox.add_edge_travel_times` calcula `travel_time`. El atributo
  `maxspeed` original no se sobrescribe. `lanes` y `name` no se imputan, porque ningún
  cálculo los usa.
- **Alternativas:** el diccionario manual del Hito 1 (primary 50, secondary 40, tertiary 30,
  residential 20 y el resto 30 km/h), eliminar las aristas sin dato o usar una velocidad
  constante.
- **Por qué:** las velocidades del diccionario no tenían fuente; las de `add_edge_speeds`
  salen de los propios datos de OSM del área y mantienen la jerarquía vial. Se conserva el
  100 % de las aristas.
- **Detalles:** una arista tiene velocidad *observada* solo si OSMnx puede leer un número de
  su `maxspeed` (parser `ox.routing._clean_maxspeed`). Textos como `maxspeed='none'` (los
  `busway` del Metropolitano) cuentan como imputados. Las listas de `highway` se ordenan
  antes de imputar, porque su orden tras la simplificación cambia entre ejecuciones y la
  imputación agrupa por el primer tipo (veredicto A ronda 1, H1).
- **Fuente:** documentación de `ox.routing.add_edge_speeds` (osmnx 2.1.1). La etiqueta
  ausente se registra en `pct.sin_*` (grafo descargado) y la velocidad imputada en
  `pct.speed_imputada` (grafo de análisis).

### D7. Umbral de "corredor crítico"
- **Decisión:** el top 5 % de nodos y de aristas por betweenness.
- **Alternativas:** el top 1 % o el top 10 %, o un umbral por desviación estándar.
- **Por qué:** es el criterio del Hito 1 y deja un número de corredores interpretable en el
  mapa. Conviene comprobar la sensibilidad con el top 1 % y el top 10 %.
- **Fuente:** Hito 1.

### D8. Modelo nulo
- **PENDIENTE.** Grilla regular de densidad equivalente, o grafo aleatorio espacial con los
  mismos nodos y aristas (reconexión que preserve el grado). Hay que elegir uno y
  justificarlo.

### D9. Simulación de cortes
- **Decisión:** se incluye. Se comparan cortes aleatorios (con varias repeticiones,
  `seed=42`) frente a cortes dirigidos por betweenness, y se mide la eficiencia global y el
  tamaño de la componente gigante.
- **Alternativas:** dejarlo como trabajo futuro.
- **Por qué:** se anunció en el Hito 1 y aporta a Rigor e Interpretación.
- **Fuente:** decisión del equipo del 28/11/2026.

### D10. Componentes desconectados: componente fuertemente conexo gigante
- **Decisión:** `01` conserva el mayor componente débilmente conexo (`retain_all=False`) y
  `02` restringe el grafo de análisis al **componente fuertemente conexo (SCC) gigante**. Los
  conteos de la descarga (`red.nodos`, `red.*.<distrito>`) se registran antes de restringir,
  y los del análisis, en `red.*_scc`.
- **Alternativas:** analizar el componente débil completo (con pares sin ruta), o tratar el
  grafo como no dirigido.
- **Por qué:** en un grafo dirigido, un nodo fuera del SCC gigante no tiene ruta de ida y
  vuelta con el resto (casi siempre por sentidos únicos en el borde del área). Closeness,
  eficiencia global y diámetro exigen que todo par sea alcanzable; así se definen sin casos
  especiales y la red sigue respetando `oneway`.
- **Fuente:** enunciado §3.1 ("tratamiento de componentes desconectados"). La fracción que
  se conserva queda en `pct.nodos_en_scc`.
