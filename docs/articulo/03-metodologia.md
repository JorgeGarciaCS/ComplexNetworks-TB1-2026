# 3. Metodología

El pipeline está en ocho notebooks (`notebooks/01`–`05` y `07`–`09`; la cartografía pasó de `06` a `09` porque usa los resultados de `08`). Cada uno lee de disco lo que produjo
el anterior, y todas las cifras de este artículo salen de `reports/cifras.json`, que escriben
los notebooks. Las decisiones metodológicas, con sus alternativas, están en
`docs/decisiones.md` (D1–D12).

## 3.1 Datos

**Área de estudio.** Miraflores, San Isidro, Surquillo y Barranco, cuatro distritos contiguos
del centro-sur de Lima que suman 26.52 km² <!-- CIFRA: area.km2 = 26.52 -->: San Isidro 9.69 km²
<!-- CIFRA: area.km2.san_isidro = 9.69 -->, Miraflores 9.45 km² <!-- CIFRA: area.km2.miraflores = 9.45 -->,
Surquillo 4.58 km² <!-- CIFRA: area.km2.surquillo = 4.58 --> y Barranco 2.81 km²
<!-- CIFRA: area.km2.barranco = 2.81 -->. Se eligieron porque, juntos, superan el tamaño mínimo
que exige el estudio, forman una trama continua y tienen morfologías contrastantes (D1).

**Consulta a OSM.** Los límites distritales se obtuvieron con `ox.geocode_to_gdf` (Nominatim) y
la red con `ox.graph_from_polygon` sobre la **unión** de los cuatro polígonos, con
`network_type='drive'`, para no cortar las vías que cruzan las fronteras internas. El tipo
`drive` corresponde a un estudio de corredores de tránsito vehicular, cuyas rutas dependen de
los sentidos de circulación (D2). Los datos son de OpenStreetMap (OpenStreetMap contributors,
2026) y tienen fecha 2026-11-29T18:38:47Z
<!-- CIFRA: datos.fecha_osm = 2026-11-29T18:38:47Z --> (marca `timestamp_osm_base` de Overpass)
y se procesaron con OSMnx 2.1.1 <!-- CIFRA: version.osmnx = 2.1.1 -->. La consulta exacta está
en el Anexo A (sección 8).

**Grafo obtenido.** Con `simplify=True`, el grafo tiene 3 973 nodos <!-- CIFRA: red.nodos = 3973 -->
y 8 053 aristas <!-- CIFRA: red.aristas = 8053 -->. La simplificación fusiona los nodos que solo
describen la geometría de una calle: la misma consulta sin simplificar tenía 16 926 nodos
<!-- CIFRA: red.nodos_sin_simplificar = 16926 -->, así que se eliminó el 76.5 %
<!-- CIFRA: pct.reduccion_nodos_simplify = 76.5 --> de los nodos y el 65.0 %
<!-- CIFRA: pct.reduccion_aristas_simplify = 65.0 --> de las aristas (D1b).

**Valores faltantes.** Al 24.1 % <!-- CIFRA: pct.sin_maxspeed = 24.1 --> de las aristas les falta
`maxspeed`, al 31.9 % <!-- CIFRA: pct.sin_lanes = 31.9 --> `lanes` y al 5.2 %
<!-- CIFRA: pct.sin_name = 5.2 --> `name`. La completitud varía mucho por distrito: Surquillo
carece de `maxspeed` en el 47.9 % <!-- CIFRA: pct.sin_maxspeed.surquillo = 47.9 --> de sus
aristas, frente al 13.0 % <!-- CIFRA: pct.sin_maxspeed.san_isidro = 13.0 --> de San Isidro.

**Capa complementaria.** Se descargaron 349 puntos de interés <!-- CIFRA: red.pois = 349 --> que
atraen viajes: 197 de educación <!-- CIFRA: red.pois.educacion = 197 --> (colegios y
universidades), 89 de salud <!-- CIFRA: red.pois.salud = 89 --> (hospitales y clínicas) y 63
de comercio mayor <!-- CIFRA: red.pois.comercio = 63 --> (centros comerciales y supermercados).

**Limpieza y normalización.**

- **Proyección.** Todo se proyecta a EPSG:32718 (UTM 18S, metros) antes de calcular
  distancias, áreas o densidades.
- **Carril exclusivo del Metropolitano.** Se excluyeron 37 aristas `busway`
  <!-- CIFRA: red.aristas_busway_excluidas = 37 --> (`access=no`), que OSMnx incluye en la red
  `drive` pero no pueden usar los autos (D12).
- **Componentes desconectados.** OSMnx conserva el mayor componente débilmente conexo. Como
  el grafo es dirigido, el análisis se restringe al componente **fuertemente** conexo gigante,
  para que todo par de nodos tenga ruta de ida y vuelta: 3 871 nodos
  <!-- CIFRA: red.nodos_scc = 3871 --> (el 97.4 % <!-- CIFRA: pct.nodos_en_scc = 97.4 -->) y 7 864
  aristas <!-- CIFRA: red.aristas_scc = 7864 --> (D10). Los nodos excluidos son, sobre todo,
  tramos de sentido único en el borde del área.
- **Velocidades.** La velocidad de las aristas sin `maxspeed` numérico se imputa con la media
  observada de su tipo de vía (`ox.add_edge_speeds`), lo que afecta al 23.9 %
  <!-- CIFRA: pct.speed_imputada = 23.9 --> de las aristas del grafo de análisis. El tiempo de
  viaje es longitud entre velocidad. `lanes` y `name` no se imputan, porque ningún cálculo los
  usa (D6).

## 3.2 Construcción de la red

- **Nodos y aristas.** Un nodo es una intersección o un final de vía; una arista es un
  segmento de calle entre dos nodos, en un sentido de circulación. Una calle de doble sentido
  aporta dos aristas.
- **Dirigido o no dirigido.** Lo que depende de rutas (betweenness, closeness, eficiencia,
  diámetro, PageRank y cortes) se calcula en el `MultiDiGraph` **dirigido**, que respeta
  `oneway`: un sentido único cambia la ruta más corta y, con ella, los corredores. El grado,
  $P(k)$, el clustering, los puentes y la comparación con los modelos nulos usan el **grafo
  simple no dirigido**, en el que el grado es el número de intersecciones vecinas (D3).
- **Ponderación.** Cada análisis de rutas se hace con dos pesos: `length` (ruta más corta en
  metros) y `travel_time` (ruta más rápida en segundos). El primero refleja la geometría; el
  segundo, la jerarquía vial, porque las avenidas permiten más velocidad (D4).
- **Integración espacial.** Cada nodo recibe su distrito por join espacial con los polígonos
  en EPSG:32718. Cada POI, con centroide calculado ya en metros, se asocia a la intersección
  más cercana (`poi_count`).

## 3.3 Análisis y métricas

- **Métricas globales**, para la red conjunta y para el subgrafo de cada distrito: nodos,
  aristas, grado medio, densidad de intersecciones (nodos con más de una calle, por km²),
  longitud y densidad vial (km de calle por km²), circuity de segmento, eficiencia relativa
  $E/E_{ideal}$ exacta sobre todos los pares, diámetro en metros y en número de aristas, y
  componentes.
- **Métricas locales:** $P(k)$, clustering, centralidad de grado, closeness por longitud y
  PageRank, calculadas en la red conjunta y promediadas por distrito.
- **Betweenness exacta** de nodos y de aristas, por longitud y por tiempo, sin muestreo
  (D5). Los rankings se comparan con la correlación de Spearman y con el índice de Jaccard de
  sus conjuntos más altos. Spearman es una correlación de rangos: compara el orden de los
  elementos (nodos o aristas) y no sus valores, lo que la hace adecuada para la betweenness,
  cuya distribución está muy sesgada (pocos elementos concentran valores muy altos). Jaccard
  mide cuánto se solapan los conjuntos críticos de dos rankings: $J(A, B) = |A \cap B| / |A
  \cup B|$, el tamaño de la intersección entre el de la unión, de 0 (ningún elemento en común)
  a 1 (conjuntos idénticos).
- **Corredores críticos:** el 5 % de nodos y de aristas con mayor betweenness por longitud
  (D7), contrastado con las vías arteriales de OSM (`motorway`, `trunk`, `primary`,
  `secondary` y sus enlaces; D11), con los POI y con umbrales de 1 % y 10 % como análisis de
  sensibilidad.
- **Modelos nulos (D8):** una grilla regular con el mismo número aproximado de nodos sobre la
  misma área, y un grafo aleatorio espacial con los mismos nodos, en las mismas posiciones y
  con el mismo número de aristas, elegidas al azar entre las de la triangulación de Delaunay
  de esos puntos sobre un árbol generador aleatorio. Se generaron 30 realizaciones
  <!-- CIFRA: nulo.R = 30 -->. La eficiencia y las distancias se estiman desde 500 orígenes
  <!-- CIFRA: nulo.S = 500 --> fijos; el error de esa estimación frente al cálculo exacto es
  del 0.43 % <!-- CIFRA: error.eficiencia_muestreo_nulo_pct = 0.43 -->.
- **Cortes de vía (D9):** se retiran segmentos en orden aleatorio (30 repeticiones
  <!-- CIFRA: cortes.R = 30 -->) o por betweenness descendente (ataque estático, calculado una
  vez sobre la red intacta), hasta el 50 % <!-- CIFRA: cortes.f_max = 0.5 --> de las aristas. En
  cada paso se miden la eficiencia relativa a la red intacta, estimada desde 500 orígenes
  <!-- CIFRA: cortes.S = 500 --> con un error del 0.39 %
  <!-- CIFRA: error.eficiencia_muestreo_cortes_pct = 0.39 -->, y el tamaño del componente
  fuertemente conexo gigante. Se repite en cada distrito y se buscan puentes y puntos de
  articulación en el grafo no dirigido.

## 3.4 Herramientas

Python 3 con OSMnx 2.1.1 <!-- CIFRA: version.osmnx = 2.1.1 -->, NetworkX 3.7
<!-- CIFRA: version.networkx = 3.7 --> (Hagberg et al., 2008), GeoPandas 1.2.0
<!-- CIFRA: version.geopandas = 1.2.0 -->, Shapely 2.2.0 <!-- CIFRA: version.shapely = 2.2.0 -->,
NumPy 2.5.5 <!-- CIFRA: version.numpy = 2.5.5 -->, SciPy (SciPy developers, s. f.), Matplotlib
3.11.2 <!-- CIFRA: version.matplotlib = 3.11.2 --> y Rtree 1.4.1 <!-- CIFRA: version.rtree = 1.4.1 -->.
Las distancias entre todos los pares se calculan con `scipy.sparse.csgraph.dijkstra`.

**Reproducibilidad.** Los notebooks están versionados en Git, la semilla es fija (`seed = 42`),
el entorno está en `requirements.txt` y se gestiona con uv, y el grafo, los polígonos y los POI
descargados se guardan en `data/` con su hash SHA-256. `scripts/ejecutar_todo.py` ejecuta el
pipeline de principio a fin, y `scripts/check_cifras.py` comprueba que cada cifra del texto
coincida con la que calculó el código.
