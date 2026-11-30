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

### D3. Grafo dirigido o no dirigido (cerrada en el bloque B)
- **Decisión:** lo que depende de rutas (betweenness, closeness, eficiencia global, diámetro,
  PageRank y la simulación de cortes) se calcula en el **`MultiDiGraph` dirigido**, que
  respeta `oneway`. El grado, $P(k)$, el clustering, los puentes y la comparación con los
  modelos nulos se calculan en el **grafo simple no dirigido** (mínima longitud entre aristas
  paralelas o de sentido opuesto).
- **Alternativas:** todo dirigido, o todo no dirigido.
- **Por qué:** los sentidos de circulación cambian las rutas más cortas y, con ellas, los
  corredores. Pero el grado de una intersección es el número de intersecciones vecinas, el
  clustering de networkx no está definido para multigrafos dirigidos, y los modelos nulos no
  tienen sentidos de circulación.
- **Eficiencia global sobre el `MultiDiGraph`** (`src/redes.py`, la misma en `04` y `08`):
  $E = \frac{1}{N(N-1)}\sum_{i \neq j} 1/d_{ij}$ (Latora y Marchiori), con $d_{ij}$ la distancia
  dirigida más corta en metros, usando entre aristas paralelas la de menor `length`; un par
  sin ruta aporta 0. Se reporta $E/E_{ideal}$, con $E_{ideal}$ calculada con distancias
  euclidianas sobre los mismos pares.
- **Fuente:** enunciado §3.2 ("dirigido o no dirigido; justificación respecto de oneway").

### D4. Pesos: longitud y tiempo de viaje
- **Decisión:** la betweenness se calcula dos veces, con `weight='length'` y con
  `weight='travel_time'`, y se comparan los rankings.
- **Alternativas:** sin peso (topológica) o solo la longitud (lo que hizo el Hito 1).
- **Por qué:** el tiempo refleja la jerarquía vial (avenidas más rápidas) y la longitud, la
  geometría. Si los dos rankings coinciden, el resultado es más robusto.
- **Fuente:** definición de "hecho" (AGENTS §6).

### D5. Betweenness exacta (cerrada en el bloque B)
- **Decisión:** betweenness **exacta** de nodos y de aristas (todos los pares, sin `k`), por
  longitud y por tiempo. Cada cálculo tarda pocos minutos (tiempos impresos en `05`).
- **Alternativas:** aproximación por muestreo con `k` orígenes.
- **Por qué:** con el tamaño del grafo de análisis el cálculo exacto es factible, y así no hay
  error de muestreo que declarar (AGENTS §3.6).
- **Muestreo en otros cálculos:** la eficiencia del modelo nulo (`07`) y de los cortes (`08`)
  sí se estima con una muestra fija de orígenes (`seed = 42`), con su error frente al cálculo
  exacto registrado en `error.*`.
- **Fuente:** enunciado ("se admite betweenness aproximada… siempre que se declare… y se
  discuta el error").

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
  su `maxspeed` (parser `ox.routing._clean_maxspeed`); un texto no numérico cuenta como
  imputado. En la descarga, los únicos así eran los `busway` del Metropolitano
  (`maxspeed='none'`), que D12 excluye antes de imputar, así que el parser queda como garantía.
  `pct.sin_maxspeed` y `pct.speed_imputada` difieren porque se miden sobre grafos distintos
  (descargado frente a análisis). Las listas de `highway` se ordenan
  antes de imputar, porque su orden tras la simplificación cambia entre ejecuciones y la
  imputación agrupa por el primer tipo (veredicto A ronda 1, H1).
- **Fuente:** documentación de `ox.routing.add_edge_speeds` (osmnx 2.1.1). La etiqueta
  ausente se registra en `pct.sin_*` (grafo descargado) y la velocidad imputada en
  `pct.speed_imputada` (grafo de análisis).

### D7. Umbral de "corredor crítico"
- **Decisión:** el top 5 % de nodos y de aristas por betweenness.
- **Alternativas:** el top 1 % o el top 10 %, o un umbral por desviación estándar.
- **Por qué:** es el criterio del Hito 1 y deja un número de corredores interpretable en el
  mapa. La sensibilidad con el top 1 % y el top 10 % se mide en `05` §6 (`*.q1`, `*.q10`).
- **Fuente:** Hito 1.

### D8. Modelo nulo (cerrada en el bloque B)
- **Decisión:** dos modelos nulos, comparados con la red real como grafos simples no
  dirigidos con peso `length`: (1) **grilla regular** con el mismo número aproximado de nodos
  sobre la misma área (determinista); (2) **grafo aleatorio espacial**: mismos nodos y
  posiciones, mismo número de aristas, elegidas al azar entre las de la triangulación de
  Delaunay sobre un árbol generador aleatorio (plano y conexo), con $R = 30$ realizaciones.
- **Alternativas:** Erdős–Rényi $G(n, m)$ (no espacial: sus aristas tendrían cualquier
  longitud), o reconexión que preserve el grado (rompe la geometría).
- **Por qué:** el enunciado sugiere "grilla regular, grafo aleatorio espacial". Los dos
  conservan lo que toda red vial comparte (planaridad, aristas cortas, tamaño), así que las
  diferencias con la red real se deben a su trazado.
- **Fuente:** enunciado §3.3 ("frente a modelos nulos (grilla regular, grafo aleatorio
  espacial)").

### D9. Simulación de cortes (cerrada en el bloque B)
- **Decisión:** se remueven **aristas** (cortes de vía), en orden aleatorio ($R = 30$, `seed =
  42 + r`) o por betweenness de aristas descendente con orden **estático**. Se mide la
  eficiencia global relativa a la red intacta (grafo dirigido, `length`, misma definición que
  en `04`), estimada con una muestra fija de orígenes con error declarado, y el componente
  fuertemente conexo gigante. Se repite por distrito.
- **Puntos únicos de falla:** un puente (teoría de grafos) es **no trivial** si su remoción
  aísla al menos 10 nodos; los demás son el último tramo de una calle sin salida.
- **Alternativas:** remover nodos, o recalcular la betweenness tras cada corte (ataque
  adaptativo).
- **Por qué:** un corte de vía cierra tramos, no intersecciones completas. Recalcular la
  betweenness costaría minutos por paso, así que el ataque estático es una cota conservadora
  del adaptativo.
- **Fuente:** enunciado (tema 3: "curvas de degradación del componente gigante y de la
  eficiencia global… puntos únicos de falla"; §4: "medidas de dispersión sobre repeticiones").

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

### D11. Qué es una vía arterial
- **Decisión:** es arterial una arista cuyo `highway` (o alguno de sus tipos, si es una lista)
  sea `motorway`, `trunk`, `primary` o `secondary`, o sus `*_link`. Un nodo es arterial si
  toca una arista arterial.
- **Alternativas:** incluir `tertiary`, o excluir `motorway` (la Vía Expresa).
- **Por qué:** son las categorías de OSM para vías de jerarquía superior; `tertiary` ya
  corresponde a vías colectoras. La Vía Expresa (`motorway`) es una vía rápida principal y
  debe contar en el contraste.
- **Fuente:** wiki de OSM (`Key:highway`) y tema 2 del enunciado ("comparación con las vías
  declaradas como arteriales en el atributo highway").

### D12. Exclusión del carril exclusivo del Metropolitano (`busway`)
- **Decisión:** `02` excluye las aristas `highway=busway` antes de buscar componentes.
- **Alternativas:** conservarlas, como hace OSMnx en la red `drive`.
- **Por qué:** son el corredor exclusivo del Metropolitano (`access=no`): los vehículos
  particulares no pueden usarlo. Con ellas, las rutas más cortas pasarían por el carril del
  bus y la betweenness de la Vía Expresa quedaría distorsionada. Cambia levemente las cifras
  del bloque A (`red.*_scc`, `pct.speed_imputada`).
- **Fuente:** etiquetas `highway=busway` y `access=no` de esas aristas en OSM; tema 2
  (corredores de tránsito vehicular). Conteo en `red.aristas_busway_excluidas`.
