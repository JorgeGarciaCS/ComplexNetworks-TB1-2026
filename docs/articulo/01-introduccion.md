# 1. Introducción

Lima Metropolitana concentra viajes residenciales, laborales y comerciales en una trama vial
que creció por agregación de urbanizaciones con trazados distintos. En los distritos del
centro-sur de la ciudad, como Miraflores, San Isidro, Surquillo y Barranco, conviven el centro
financiero de San Isidro, el eje comercial y turístico de Miraflores, la trama densa y mixta de
Surquillo y el tejido histórico de Barranco, cruzados por vías rápidas como la Vía Expresa
(Paseo de la República) y limitados al oeste por el acantilado de la Costa Verde. Identificar
qué tramos de esa red sostienen la conectividad del conjunto importa para priorizar el
mantenimiento, planificar desvíos ante obras o accidentes y evaluar la vulnerabilidad del
sistema.

Una inspección visual del mapa no basta para responder esa pregunta: una avenida ancha no es
necesariamente la más utilizada en las rutas posibles, y una calle secundaria puede ser
imprescindible si conecta dos zonas. La teoría de redes complejas ofrece un marco cuantitativo.
Representada como grafo, la red vial permite medir cuántas rutas más cortas pasan por cada
intersección o segmento (centralidad de intermediación o *betweenness*), qué tan eficiente es
el conjunto y cómo se degrada cuando se cortan vías. A diferencia de las redes abstractas que
estudian los modelos de mundo pequeño (Watts y Strogatz, 1998) o libres de escala (Barabási y
Albert, 1999), la red vial es un **grafo espacial** y casi planar: sus nodos tienen posición,
sus aristas tienen longitud y su grado está acotado por la geometría (Barthélemy, 2011). Esas
restricciones condicionan qué propiedades de mundo pequeño, de percolación y de resiliencia
pueden esperarse de ella (Albert et al., 2000).

El caso es relevante por tres razones. Los cuatro distritos forman un área continua, así que
las rutas cruzan libremente sus límites administrativos; tienen morfologías contrastantes,
lo que permite comparar; y los datos abiertos de OpenStreetMap (OSM) permiten construir la red
de forma reproducible, aunque con atributos incompletos que hay que tratar explícitamente.

**Objetivo general.** Identificar los corredores críticos de la red vial vehicular de
Miraflores, San Isidro, Surquillo y Barranco mediante centralidad de intermediación, y evaluar
su coincidencia con la jerarquía vial declarada en OSM y su papel en la resiliencia de la red.

**Objetivos específicos.**

1. Construir y limpiar el grafo dirigido y ponderado de la red vehicular de los cuatro
   distritos a partir de OSM, con su calidad de datos documentada.
2. Calcular la betweenness exacta de intersecciones y segmentos por longitud y por tiempo de
   viaje, y contrastar ambos rankings.
3. Comparar los corredores críticos con las vías arteriales de OSM y con la ubicación de
   equipamientos que atraen viajes.
4. Caracterizar la red y cada distrito con métricas globales y locales, y contrastarlas con
   modelos nulos espaciales.
5. Medir la resiliencia de la red ante cortes aleatorios y dirigidos, e identificar sus puntos
   únicos de falla.
