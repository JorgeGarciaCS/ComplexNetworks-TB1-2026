# 4. Resultados

## 4.1 Estructura global de la red y comparación entre distritos

La red de análisis tiene 3 871 nodos <!-- CIFRA: red.nodos_scc = 3871 --> y 532.3 km de calles
<!-- CIFRA: red.longitud_km = 532.3 -->, con una densidad de 141.5 intersecciones por km²
<!-- CIFRA: red.densidad_intersecciones = 141.5 --> y 20.07 km de calle por km²
<!-- CIFRA: red.densidad_vial = 20.07 -->. Su grado medio es 3.24 <!-- CIFRA: red.k_medio = 3.24 -->
y el grado máximo, 6 <!-- CIFRA: red.k_max = 6 -->: como se espera en una red espacial, no hay
hubs. La Figura 1 muestra que $P(k)$ se concentra en las intersecciones de tres calles, el
60.5 % <!-- CIFRA: pct.nodos_grado_3 = 60.5 -->, y de cuatro, el 31.6 %
<!-- CIFRA: pct.nodos_grado_4 = 31.6 -->. Solo el 3.5 % <!-- CIFRA: pct.nodos_grado_1 = 3.5 --> de
los nodos son calles sin salida.

![Figura 1. Distribución de grado de la red vial](../img/fig_distribucion_grado.png)

*Figura 1.* Distribución de grado $P(k)$ en el grafo simple no dirigido. Fuente: elaboración
propia con datos de OSM.

La eficiencia relativa de la red conjunta es 0.709 <!-- CIFRA: red.eficiencia_relativa = 0.709 -->:
las rutas más cortas, respetando los sentidos de circulación, conservan algo más de dos tercios
de la eficiencia de una red ideal de líneas rectas. Los segmentos son casi rectos (circuity de
segmento 1.019 <!-- CIFRA: red.circuity = 1.019 -->), y la ruta más larga entre dos
intersecciones mide 10 581 m <!-- CIFRA: red.diametro_m = 10581 --> y atraviesa 108 aristas
<!-- CIFRA: red.diametro_aristas = 108 -->. El clustering medio es bajo, 0.0461
<!-- CIFRA: red.clustering = 0.0461 -->, propio de una trama de manzanas cuadrangulares en la que
casi no hay triángulos.

La Tabla 1 compara los distritos (el Mapa 3, en la sección 4.4, lo resume en coropletas junto
con su resiliencia). Las métricas de estructura (grado medio, densidades, eficiencia relativa
y diámetro) se calculan en el subgrafo de cada distrito, así que incluyen un efecto de borde;
el clustering se calcula en la red conjunta y se promedia por distrito, y el porcentaje sin
`maxspeed` cuenta las aristas descargadas de cada distrito. Las filas que se comparan (grado
medio, densidades, eficiencia relativa, clustering y faltantes) están normalizadas por área,
por número de nodos o por número de aristas. Los nodos descargados y el diámetro en metros, en
cambio, son magnitudes absolutas: muestran la escala de cada distrito y no se comparan como
indicadores de calidad de la red.

*Tabla 1.* Métricas por distrito.

| Métrica | Miraflores | San Isidro | Surquillo | Barranco |
|---|---|---|---|---|
| Nodos descargados | 1 373 <!-- CIFRA: red.nodos.miraflores = 1373 --> | 1 353 <!-- CIFRA: red.nodos.san_isidro = 1353 --> | 846 <!-- CIFRA: red.nodos.surquillo = 846 --> | 401 <!-- CIFRA: red.nodos.barranco = 401 --> |
| Grado medio $\langle k \rangle$ | 3.31 <!-- CIFRA: red.k_medio.miraflores = 3.31 --> | 3.17 <!-- CIFRA: red.k_medio.san_isidro = 3.17 --> | 3.05 <!-- CIFRA: red.k_medio.surquillo = 3.05 --> | 3.08 <!-- CIFRA: red.k_medio.barranco = 3.08 --> |
| Intersecciones por km² | 135.8 <!-- CIFRA: red.densidad_intersecciones.miraflores = 135.8 --> | 131.2 <!-- CIFRA: red.densidad_intersecciones.san_isidro = 131.2 --> | 171.7 <!-- CIFRA: red.densidad_intersecciones.surquillo = 171.7 --> | 109.6 <!-- CIFRA: red.densidad_intersecciones.barranco = 109.6 --> |
| km de calle por km² | 19.53 <!-- CIFRA: red.densidad_vial.miraflores = 19.53 --> | 18.06 <!-- CIFRA: red.densidad_vial.san_isidro = 18.06 --> | 21.68 <!-- CIFRA: red.densidad_vial.surquillo = 21.68 --> | 14.52 <!-- CIFRA: red.densidad_vial.barranco = 14.52 --> |
| Eficiencia relativa | 0.684 <!-- CIFRA: red.eficiencia_relativa.miraflores = 0.684 --> | 0.664 <!-- CIFRA: red.eficiencia_relativa.san_isidro = 0.664 --> | 0.646 <!-- CIFRA: red.eficiencia_relativa.surquillo = 0.646 --> | 0.62 <!-- CIFRA: red.eficiencia_relativa.barranco = 0.62 --> |
| Diámetro (m) | 8 719 <!-- CIFRA: red.diametro_m.miraflores = 8719 --> | 7 639 <!-- CIFRA: red.diametro_m.san_isidro = 7639 --> | 6 306 <!-- CIFRA: red.diametro_m.surquillo = 6306 --> | 3 369 <!-- CIFRA: red.diametro_m.barranco = 3369 --> |
| Clustering medio | 0.0535 <!-- CIFRA: red.clustering.miraflores = 0.0535 --> | 0.0522 <!-- CIFRA: red.clustering.san_isidro = 0.0522 --> | 0.0281 <!-- CIFRA: red.clustering.surquillo = 0.0281 --> | 0.0392 <!-- CIFRA: red.clustering.barranco = 0.0392 --> |
| Aristas sin `maxspeed` (%) | 18.1 <!-- CIFRA: pct.sin_maxspeed.miraflores = 18.1 --> | 13.0 <!-- CIFRA: pct.sin_maxspeed.san_isidro = 13.0 --> | 47.9 <!-- CIFRA: pct.sin_maxspeed.surquillo = 47.9 --> | 26.9 <!-- CIFRA: pct.sin_maxspeed.barranco = 26.9 --> |

Fuente: elaboración propia con datos de OSM (`reports/tabla_distritos.csv` y `notebooks/02`–`04`).

Surquillo tiene la trama más densa, 171.7 intersecciones por km²
<!-- CIFRA: red.densidad_intersecciones.surquillo = 171.7 -->, de manzanas pequeñas y con el
menor clustering. Barranco es el menos denso y el menos eficiente: su red, limitada por el
acantilado y la quebrada de Armendáriz, alcanza una eficiencia relativa de solo 0.62
<!-- CIFRA: red.eficiencia_relativa.barranco = 0.62 -->. Miraflores es el más eficiente, con
0.684 <!-- CIFRA: red.eficiencia_relativa.miraflores = 0.684 -->, y el de mayor closeness media
(2.171 <!-- CIFRA: red.closeness_media.barranco = 2.171 --> en Barranco frente a 3.08
<!-- CIFRA: red.closeness_media.miraflores = 3.08 --> en Miraflores, en unidades de
$10^{-4}\,\text{m}^{-1}$): ocupa el centro del área y es, en promedio, el más accesible desde
el resto de la red.

La centralidad de grado y el PageRank, en cambio, casi no separan a los distritos. La primera
es proporcional al grado, que en una red vial plana está acotado y se concentra en tres o
cuatro calles por intersección. El PageRank medio es $1/N$ por construcción, porque los
valores suman 1, y los promedios distritales apenas se apartan de ese valor (salida de la
celda de métricas locales de `notebooks/04`). Ninguna de las dos distingue corredores
críticos: para eso hace falta una medida basada en rutas, como la betweenness (sección 4.2).

## 4.2 Corredores críticos

La betweenness por longitud y por tiempo ordena la red de forma parecida: la correlación de
Spearman es 0.811 <!-- CIFRA: corr.spearman_nodos = 0.811 --> en los nodos y 0.81
<!-- CIFRA: corr.spearman_aristas = 0.81 --> en las aristas. Pero en el extremo superior, que es
lo que define un corredor crítico, los conjuntos difieren: el 5 % de aristas más altas por
longitud y por tiempo solo comparte un índice de Jaccard de 0.298
<!-- CIFRA: corr.jaccard_aristas.q5 = 0.298 -->. El Mapa 1 lo muestra. Por longitud, el flujo
potencial se reparte entre muchas avenidas paralelas; por tiempo, se concentra en las vías
rápidas: la Vía Expresa, la avenida Tomás Marsano, la avenida Andrés Aramburú y la avenida
Angamos Este, que son las calles con más longitud en el top 5 % por tiempo.

![Mapa 1. Corredores de flujo potencial](../img/mapa1_corredores_aristas.png)

*Mapa 1.* Betweenness de aristas por longitud (izquierda) y por tiempo de viaje (derecha); se
dibuja la quinta parte de las aristas con mayor valor. EPSG:32718. Fuente: elaboración propia con datos
de OSM.

Con el umbral del 5 % hay 194 intersecciones críticas <!-- CIFRA: top.n_nodos_top5 = 194 --> y
394 segmentos críticos <!-- CIFRA: top.n_aristas_top5 = 394 -->. Las intersecciones se
concentran en Miraflores, con 91 <!-- CIFRA: top.nodos_top5.miraflores = 91 -->, y en Surquillo,
con 62 <!-- CIFRA: top.nodos_top5.surquillo = 62 -->; San Isidro tiene 33
<!-- CIFRA: top.nodos_top5.san_isidro = 33 --> y Barranco solo 8
<!-- CIFRA: top.nodos_top5.barranco = 8 -->. Las de mayor intermediación por longitud, en orden,
están sobre el eje de la avenida Angamos:

*Tabla 2.* Intersecciones con mayor betweenness por longitud (ranking completo en
`reports/top5_nodos.csv`).

| Intersección | Distrito | Tipo de vía |
|---|---|---|
| Av. Angamos Este y Av. Tomás Marsano | Surquillo | `primary` |
| Av. Angamos Este, Av. Angamos Oeste y Av. Arequipa | Miraflores | `primary`/`secondary` |
| Av. Angamos Este y Av. Paseo de la República (Vía Expresa) | Miraflores | `primary` |
| Av. Angamos Este y Av. Paseo de la República (Vía Expresa) | Surquillo | `primary` |
| Av. Paseo de la República y Av. Ricardo Palma | Miraflores | `primary`/`secondary` |

**Contraste con la jerarquía de OSM.** El Mapa 2 superpone los segmentos críticos con las vías
arteriales. El 80.7 % <!-- CIFRA: top.pct_arterial_aristas = 80.7 --> de los segmentos críticos
por longitud son arteriales, frente al 27.1 % <!-- CIFRA: top.pct_arterial_base_aristas = 27.1 -->
de la red: la betweenness recupera en buena medida la jerarquía declarada. Por tiempo, la
proporción sube al 94.7 % <!-- CIFRA: top.pct_arterial_aristas_tt = 94.7 -->, porque las
velocidades más altas de las arteriales atraen las rutas más rápidas. Para los nodos, el 89.2 %
<!-- CIFRA: top.pct_arterial_nodos = 89.2 --> de las intersecciones críticas toca una arteria,
frente al 42.9 % <!-- CIFRA: top.pct_arterial_base_nodos = 42.9 --> de todas. El resto, en
naranja en el Mapa 2, son calles colectoras o residenciales que funcionan como corredores sin
estar clasificadas como tales: por ejemplo, la calle Berlín y la avenida 28 de Julio en
Miraflores, o las avenidas Juan de Arona y Enrique Canaval y Moreyra en San Isidro.

![Mapa 2. Segmentos críticos frente a vías arteriales](../img/mapa2_arteriales_vs_criticos.png)

*Mapa 2.* Segmentos críticos (top 5 % por longitud) arteriales y no arteriales, sobre las vías
arteriales de OSM. EPSG:32718. Fuente: elaboración propia con datos de OSM.

El resultado es estable frente al umbral: el porcentaje arterial del top es 79.7 %
<!-- CIFRA: top.pct_arterial_aristas.q1 = 79.7 --> con el 1 % y 74.3 %
<!-- CIFRA: top.pct_arterial_aristas.q10 = 74.3 --> con el 10 %. La coincidencia entre longitud y
tiempo sí depende del umbral: el Jaccard de aristas crece de 0.162
<!-- CIFRA: corr.jaccard_aristas.q1 = 0.162 --> en el 1 % a 0.434
<!-- CIFRA: corr.jaccard_aristas.q10 = 0.434 --> en el 10 %.

**Intersecciones frente a segmentos.** La betweenness de un nodo y la mayor de sus aristas están
casi perfectamente correlacionadas (Spearman 0.989 <!-- CIFRA: corr.spearman_nodo_arista = 0.989 -->),
y el 91.8 % <!-- CIFRA: top.pct_nodos_top_con_arista_top = 91.8 --> de las intersecciones críticas
toca un segmento crítico. Lo inverso no se cumple: solo el 55.8 %
<!-- CIFRA: top.pct_aristas_top_con_nodo_top = 55.8 --> de los segmentos críticos tiene un extremo
crítico. Hay tramos largos de corredor, sin cruces importantes, cuyos extremos son
intersecciones ordinarias.

**Equipamientos.** Los POI no explican la intermediación: la correlación entre betweenness y
`poi_count` es prácticamente nula (Spearman 0.002 <!-- CIFRA: corr.spearman_bc_poi = 0.002 -->), y
solo el 5.7 % <!-- CIFRA: top.pct_nodos_poi_en_top5 = 5.7 --> de los nodos con un POI está en el
top. Las intersecciones críticas tienen en promedio 0.098 POI <!-- CIFRA: top.poi_medio_top5 = 0.098 -->,
frente a 0.09 <!-- CIFRA: top.poi_medio_resto = 0.09 --> en el resto.

## 4.3 Comparación con los modelos nulos

*Tabla 3.* Red real frente a los modelos nulos (grafos simples no dirigidos, peso `length`).
Grafo aleatorio espacial: media ± desviación estándar en 30 realizaciones
<!-- CIFRA: nulo.R = 30 -->.

| Métrica | Red real | Grilla regular | Aleatorio espacial |
|---|---|---|---|
| Grado medio | 3.24 <!-- CIFRA: nulo.real.k_medio = 3.24 --> | 3.94 <!-- CIFRA: nulo.grilla.k_medio = 3.94 --> | 3.24 <!-- CIFRA: nulo.aleatorio.k_medio.media = 3.24 --> (igual por construcción) |
| Clustering | 0.0461 <!-- CIFRA: nulo.real.clustering = 0.0461 --> | 0.0 <!-- CIFRA: nulo.grilla.clustering = 0.0 --> | 0.1849 <!-- CIFRA: nulo.aleatorio.clustering.media = 0.1849 --> ± 0.0049 <!-- CIFRA: nulo.aleatorio.clustering.de = 0.0049 --> |
| Eficiencia relativa | 0.8099 <!-- CIFRA: nulo.real.eficiencia_relativa = 0.8099 --> | 0.8005 <!-- CIFRA: nulo.grilla.eficiencia_relativa = 0.8005 --> | 0.7516 <!-- CIFRA: nulo.aleatorio.eficiencia_relativa.media = 0.7516 --> ± 0.005 <!-- CIFRA: nulo.aleatorio.eficiencia_relativa.de = 0.005 --> |
| Circuity de rutas | 1.217 <!-- CIFRA: nulo.real.circuity_rutas = 1.217 --> | 1.273 <!-- CIFRA: nulo.grilla.circuity_rutas = 1.273 --> | 1.291 <!-- CIFRA: nulo.aleatorio.circuity_rutas.media = 1.291 --> ± 0.009 <!-- CIFRA: nulo.aleatorio.circuity_rutas.de = 0.009 --> |
| Distancia media (m) | 3 372 <!-- CIFRA: nulo.real.distancia_media_m = 3372 --> | 3 411 <!-- CIFRA: nulo.grilla.distancia_media_m = 3411 --> | 3 573 <!-- CIFRA: nulo.aleatorio.distancia_media_m.media = 3573 --> ± 25.9 <!-- CIFRA: nulo.aleatorio.distancia_media_m.de = 25.9 --> |
| Diámetro observado (m) | 9 875 <!-- CIFRA: nulo.real.diametro_m = 9875 --> | 9 885 <!-- CIFRA: nulo.grilla.diametro_m = 9885 --> | 11 563 <!-- CIFRA: nulo.aleatorio.diametro_m.media = 11563 --> ± 1 777.9 <!-- CIFRA: nulo.aleatorio.diametro_m.de = 1777.9 --> |

Fuente: elaboración propia (`reports/modelo_nulo.csv`).

La red real es **más eficiente** que el grafo aleatorio espacial con los mismos nodos y el mismo
número de aristas, y sus rutas se desvían menos (circuity de rutas 1.217
<!-- CIFRA: nulo.real.circuity_rutas = 1.217 --> frente a 1.291
<!-- CIFRA: nulo.aleatorio.circuity_rutas.media = 1.291 -->). Su clustering es cuatro veces
menor: un grafo aleatorio planar está lleno de triángulos y la trama de manzanas casi no los
tiene. Frente a la grilla, la red real alcanza una eficiencia algo mayor con menos aristas por
nodo: las avenidas que cortan la trama en diagonal, como Del Ejército, Roca y Boloña o Santa
Cruz en Miraflores, acortan rutas que en un damero perfecto exigirían recorrer dos lados de un
rectángulo.

## 4.4 Resiliencia ante cortes de vía

La Figura 2 muestra cómo cae la eficiencia al retirar segmentos. Retirar el 5 % de las aristas
de mayor betweenness deja la eficiencia en 0.747 <!-- CIFRA: cortes.E_dirigido.f5 = 0.747 --> de
la original, frente a 0.869 <!-- CIFRA: cortes.E_aleatorio.f5 = 0.869 --> si se retiran al azar;
con el 10 %, queda en 0.539 <!-- CIFRA: cortes.E_dirigido.f10 = 0.539 --> frente a 0.7
<!-- CIFRA: cortes.E_aleatorio.f10 = 0.7 -->. La eficiencia cae a la mitad con el 10.7 %
<!-- CIFRA: cortes.f_mitad.dirigido = 10.7 --> de las aristas en el ataque dirigido y con el 15.3 %
<!-- CIFRA: cortes.f_mitad.aleatorio.media = 15.3 --> ± 0.6 % <!-- CIFRA: cortes.f_mitad.aleatorio.de = 0.6 -->
en las fallas aleatorias. Las 30 repeticiones <!-- CIFRA: cortes.f_mitad.aleatorio.reps_que_alcanzan = 30 -->
llegan a ese umbral. El componente fuertemente conexo gigante sigue el mismo patrón, con una
caída más brusca en el ataque. A partir de una cuarta parte de aristas retiradas las dos curvas
convergen: la red ya está fragmentada, sea cual sea el orden.

![Figura 2. Degradación ante cortes de vía](../img/fig_curvas_cortes.png)

*Figura 2.* Eficiencia global relativa y tamaño del componente fuertemente conexo gigante según
la fracción de aristas retiradas: fallas aleatorias (media ± 1 desviación estándar) y ataque
dirigido por betweenness. Fuente: elaboración propia.

*Tabla 4.* Resiliencia por distrito (subgrafo de cada distrito).

| Distrito | % de aristas para reducir E a la mitad: ataque dirigido | % para reducir E a la mitad: fallas aleatorias (media) | E tras retirar el 10 %: dirigido | E tras retirar el 10 %: aleatorio |
|---|---|---|---|---|
| Miraflores | 11.7 <!-- CIFRA: cortes.f_mitad.dirigido.miraflores = 11.7 --> | 15.6 <!-- CIFRA: cortes.f_mitad.aleatorio.media.miraflores = 15.6 --> | 0.554 <!-- CIFRA: cortes.E_dirigido.f10.miraflores = 0.554 --> | 0.716 <!-- CIFRA: cortes.E_aleatorio.f10.miraflores = 0.716 --> |
| San Isidro | 9.4 <!-- CIFRA: cortes.f_mitad.dirigido.san_isidro = 9.4 --> | 13.9 <!-- CIFRA: cortes.f_mitad.aleatorio.media.san_isidro = 13.9 --> | 0.484 <!-- CIFRA: cortes.E_dirigido.f10.san_isidro = 0.484 --> | 0.657 <!-- CIFRA: cortes.E_aleatorio.f10.san_isidro = 0.657 --> |
| Surquillo | 9.6 <!-- CIFRA: cortes.f_mitad.dirigido.surquillo = 9.6 --> | 14.9 <!-- CIFRA: cortes.f_mitad.aleatorio.media.surquillo = 14.9 --> | 0.49 <!-- CIFRA: cortes.E_dirigido.f10.surquillo = 0.49 --> | 0.677 <!-- CIFRA: cortes.E_aleatorio.f10.surquillo = 0.677 --> |
| Barranco | 7.5 <!-- CIFRA: cortes.f_mitad.dirigido.barranco = 7.5 --> | 14.8 <!-- CIFRA: cortes.f_mitad.aleatorio.media.barranco = 14.8 --> | 0.418 <!-- CIFRA: cortes.E_dirigido.f10.barranco = 0.418 --> | 0.665 <!-- CIFRA: cortes.E_aleatorio.f10.barranco = 0.665 --> |

Fuente: elaboración propia (`reports/resiliencia_distritos.csv`).

Ante fallas aleatorias los cuatro distritos se comportan de forma parecida; la diferencia
aparece en el ataque dirigido. Barranco pierde la mitad de su eficiencia al retirar solo el
7.5 % <!-- CIFRA: cortes.f_mitad.dirigido.barranco = 7.5 --> de sus aristas, porque su red depende
de pocos ejes norte–sur: las avenidas Almirante Miguel Grau y República de Panamá, y el tramo
final de la Vía Expresa, que concentran sus segmentos críticos. Miraflores resiste
hasta el 11.7 % <!-- CIFRA: cortes.f_mitad.dirigido.miraflores = 11.7 -->, gracias a sus
avenidas redundantes.

![Mapa 3. Comparación entre distritos](../img/mapa3_comparativo_distritos.png)

*Mapa 3.* Comparación entre distritos: densidad de intersecciones, eficiencia relativa,
aristas sin `maxspeed` y fracción de aristas que el ataque dirigido debe retirar para reducir
la eficiencia a la mitad. EPSG:32718. Fuente: elaboración propia con datos de OSM.

**Puntos únicos de falla.** El grafo no dirigido tiene 155 puentes <!-- CIFRA: cortes.puentes = 155 -->
y 146 puntos de articulación <!-- CIFRA: cortes.puntos_articulacion = 146 -->, pero casi todos son
triviales: el último tramo de una calle sin salida. Solo 2 puentes
<!-- CIFRA: cortes.puentes_no_triviales = 2 --> aíslan al menos diez intersecciones, ambos en
calles residenciales de Surquillo, y ninguno <!-- CIFRA: cortes.puentes_no_triviales_osm_bridge = 0 -->
es un puente físico de OSM. Los cruces de la Vía Expresa y de las quebradas son varios y
paralelos (Mapa 4), así que ninguno es por sí solo un punto único de falla. La vulnerabilidad
está en la concentración del flujo en pocos corredores, no en un tramo aislado.

![Mapa 4. Cortes, puntos de falla y POI](../img/mapa4_cortes_puentes_poi.png)

*Mapa 4.* Primer 10 % de aristas retiradas por el ataque dirigido, puentes no triviales,
puentes y viaductos físicos de OSM, y puntos de interés por categoría. EPSG:32718. Fuente:
elaboración propia con datos de OSM.
