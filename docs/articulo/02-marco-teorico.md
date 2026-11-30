# 2. Marco teórico

## 2.1 La red vial como grafo

Una red vial se representa como un grafo dirigido y ponderado $G = (V, E)$, en el que los nodos
$V$ son intersecciones y finales de vía, y las aristas $E$ son segmentos de calle entre ellos.
En la representación *primal* (Porta et al., 2006) cada arista conserva atributos geométricos
y semánticos: longitud, tipo de vía (`highway`), sentido (`oneway`), velocidad máxima y tiempo
de viaje. Con $N = |V|$ nodos y $L = |E|$ aristas, el grado $k_i$ de un nodo es el número de
segmentos que llegan a él, y $P(k)$ es la distribución de grados (Newman, 2010; Barabási, 2016).

## 2.2 Particularidades de las redes espaciales

Las redes viales son redes espaciales: la posición de los nodos y el costo de las aristas
restringen la topología (Barthélemy, 2011). Tres consecuencias guían este trabajo:

- **Casi planaridad.** Las calles se cruzan en intersecciones; salvo puentes y pasos a
  desnivel, el grafo se dibuja sin cruces de aristas. Eso limita el grado medio y produce
  muchas caras (manzanas).
- **Costo de las aristas.** Una arista larga es costosa de construir y de recorrer, por eso
  casi todas conectan nodos cercanos, y las distancias de red se comparan con las euclidianas
  (circuity, eficiencia relativa).
- **Ausencia de hubs.** El grado está acotado por la geometría: una intersección rara vez une
  más de cuatro o cinco calles. A diferencia de las redes libres de escala (Barabási y Albert,
  1999), $P(k)$ no tiene cola pesada, y la importancia de un nodo no está en su grado, sino en
  su posición en las rutas.

## 2.3 Centralidades

- **Intermediación (betweenness).** Para un nodo $v$, $C_B(v) = \sum_{s \neq v \neq t}
  \sigma_{st}(v)/\sigma_{st}$, donde $\sigma_{st}$ es el número de caminos más cortos entre $s$
  y $t$, y $\sigma_{st}(v)$ el número de ellos que pasa por $v$ (Freeman, 1977). La versión de
  aristas cuenta los caminos que usan cada segmento. Se calcula con el algoritmo de Brandes
  (2001). En una red vial mide **flujo potencial**: cuánto se usaría un elemento si cada
  intersección enviara un viaje a cada otra por la ruta más corta (Crucitti et al., 2006). No
  equivale a tráfico observado, que depende de la demanda real.
- **Cercanía (closeness).** Inversa de la distancia media entre un nodo y el resto: alta en
  los nodos más cercanos al resto de la red. En el grafo dirigido se usan, como hace NetworkX,
  las distancias **hacia** el nodo, así que mide lo accesible que es llegar a él desde el resto.
- **PageRank.** Probabilidad estacionaria de un caminante aleatorio que sigue las aristas
  dirigidas; en una red vial refleja la accesibilidad por los sentidos de circulación.
- **Centralidad de grado.** $k_i/(N-1)$, la más local.

## 2.4 Eficiencia, circuity y modelos nulos

La **eficiencia global** de Latora y Marchiori (2001), $E = \frac{1}{N(N-1)}\sum_{i \neq j}
1/d_{ij}$, promedia la inversa de las distancias de red y sigue definida cuando hay pares sin
ruta, que aportan cero. En redes espaciales conviene normalizarla por la eficiencia de una red
ideal de líneas rectas, $E_{ideal}$, calculada con distancias euclidianas. Así se obtiene una
**eficiencia relativa** $E/E_{ideal}$ entre 0 y 1 (Crucitti et al., 2006). La **circuity**
compara distancias de red y euclidianas: por segmento (cuánto se curva cada tramo) o por ruta
(cuánto se desvía el recorrido completo) (Boeing, 2017).

Para saber qué rasgos se deben al trazado concreto, la red se compara con **modelos nulos**
del mismo tamaño: una grilla regular (el damero ideal) y un grafo aleatorio espacial que
conserva la posición de los nodos y la planaridad. El coeficiente de **clustering** (fracción
de vecinos de un nodo que también son vecinos entre sí) separa ambos casos: es nulo en la
grilla, que no tiene triángulos, y alto en una triangulación.

## 2.5 Resiliencia

La robustez de una red se estudia retirando elementos al azar (fallas) o por orden de
importancia (ataques) y midiendo cómo caen el componente gigante y la eficiencia (Albert et
al., 2000). Las redes con hubs son robustas a fallas y frágiles a ataques; en redes espaciales
sin hubs, la fragilidad se concentra en los corredores de alta intermediación. Un **puente**,
en teoría de grafos, es una arista cuya remoción desconecta la red: un punto único de falla.

## 2.6 Trabajos previos

Porta et al. (2006) y Crucitti et al. (2006) establecieron el análisis primal de calles
urbanas y mostraron que la betweenness separa las vías estructurantes del tejido local en
ciudades con morfologías distintas. Boeing (2017) desarrolló OSMnx, que permite construir
redes viales comparables desde OSM y calcular sobre ellas métricas como la circuity y la
densidad de intersecciones. Este trabajo aplica ese marco a un área de Lima, añadiendo la
ponderación por tiempo de viaje, el contraste explícito con la jerarquía de OSM y la
simulación de cortes.
