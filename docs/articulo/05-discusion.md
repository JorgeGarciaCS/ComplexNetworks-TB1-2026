# 5. Discusión

## 5.1 Hallazgos frente a los objetivos

La red de los cuatro distritos tiene un **esqueleto de corredores** claro. Las intersecciones
y los segmentos con más flujo potencial no se reparten al azar: se alinean sobre el eje de la
avenida Angamos y sus cruces con la Vía Expresa, Tomás Marsano y Arequipa, y sobre las vías
rápidas cuando se pondera por tiempo. La betweenness **confirma la jerarquía de OSM en su
mayor parte**, pero no del todo: casi una quinta parte de los segmentos críticos por longitud
no son arteriales (80.7 % <!-- CIFRA: top.pct_arterial_aristas = 80.7 --> sí lo son). Son calles
como Berlín o 28 de Julio en Miraflores, o Juan de Arona en San Isidro, que la clasificación de
OSM no destaca pero que en la estructura de rutas cumplen una función de corredor. Ese es el
aporte del análisis de red frente a la lectura del mapa: señala tramos que conviene vigilar
aunque no figuren como avenidas principales.

El **peso** cambia la respuesta más de lo que sugiere la correlación global. Los rankings por
longitud y por tiempo se parecen en conjunto (Spearman 0.811 <!-- CIFRA: corr.spearman_nodos = 0.811 --> en nodos y 0.81 <!-- CIFRA: corr.spearman_aristas = 0.81 --> en aristas),
pero comparten pocos segmentos en el extremo superior (Jaccard 0.298
<!-- CIFRA: corr.jaccard_aristas.q5 = 0.298 --> en el top 5 %). La ruta más rápida canaliza el
flujo hacia las vías de mayor velocidad (el porcentaje arterial sube al 94.7 %
<!-- CIFRA: top.pct_arterial_aristas_tt = 94.7 -->), mientras que la ruta más corta lo reparte
entre calles paralelas. Un corredor que es crítico con los dos pesos es un candidato más
robusto que uno que solo lo es con uno.

## 5.2 Relación con el territorio

- **Tipo de vía.** La coincidencia con las arteriales indica que la jerarquía de OSM refleja
  bien la función estructural de las grandes avenidas del área.
- **Equipamiento.** Los POI casi no se relacionan con la betweenness (Spearman 0.002
  <!-- CIFRA: corr.spearman_bc_poi = 0.002 -->). No es una contradicción: la betweenness asume una
  demanda uniforme, en la que todas las intersecciones intercambian viajes, y los colegios,
  clínicas y supermercados suelen ubicarse en calles locales con acceso desde una avenida, no
  sobre el cruce de dos. Para medir la presión que los equipamientos ejercen sobre los
  corredores haría falta ponderar los pares origen–destino por la ubicación de los POI.
- **Barreras físicas.** El acantilado de la Costa Verde, la quebrada de Armendáriz entre
  Miraflores y Barranco, y la Vía Expresa, que va en trinchera, obligan a cruzar por puntos
  concretos. Sin embargo, ninguno de esos cruces es un puente no trivial en el grafo: la
  ciudad ofrece varios pasos paralelos, y la fragilidad aparece cuando se cortan varios a la
  vez, como muestra el ataque dirigido.
- **Morfología.** Surquillo combina la mayor densidad de intersecciones y el menor clustering,
  la firma de una trama de manzanas pequeñas. Barranco, al sur, con menos accesos y bordes
  naturales, tiene la menor eficiencia y la mayor vulnerabilidad dirigida.

## 5.3 Coherencia con la teoría de redes

- **Sin hubs, como predice la teoría de redes espaciales.** El grado máximo es 6
  <!-- CIFRA: red.k_max = 6 --> y $P(k)$ se concentra en $k = 3$ y $k = 4$. La red no es libre de
  escala, y la importancia de un nodo está en su intermediación, no en su grado.
- **Mundo pequeño, con matices.** La red tiene bajo clustering y distancias moderadas para su
  tamaño, pero su eficiencia está acotada por la geometría: no hay atajos de larga distancia
  como en el modelo de Watts y Strogatz. El papel de los atajos lo cumplen las vías rápidas,
  que explican que la red real supere a la grilla en eficiencia.
- **Planaridad.** Frente al grafo aleatorio espacial, también plano, la red real es más
  eficiente y mucho menos triangulada: las calles forman manzanas de cuatro lados, no
  triángulos.
- **Resiliencia.** Como en las redes complejas en general (Albert et al., 2000), el ataque
  dirigido degrada la red mucho más rápido que las fallas aleatorias. Aquí la causa no son los
  hubs, que no existen, sino la concentración de las rutas en pocos corredores. La red es
  robusta ante incidentes dispersos, pero vulnerable a cortes simultáneos en sus ejes
  principales.

## 5.4 Limitaciones

- **Flujo potencial, no tráfico.** La betweenness supone que cada par de intersecciones
  intercambia un viaje por la ruta más corta o más rápida. No hay datos de aforo, así que los
  resultados no permiten afirmar nada sobre el tráfico real ni sobre la congestión.
- **Completitud de OSM.** Al 24.1 % <!-- CIFRA: pct.sin_maxspeed = 24.1 --> de las aristas les
  falta `maxspeed`, con mucha variación entre distritos. Las velocidades imputadas son medias
  por tipo de vía: el ranking por tiempo es más incierto donde la imputación es mayor, como en
  Surquillo.
- **Efectos de borde.** Las rutas que salen del área por Lince, Jesús María, San Borja,
  Santiago de Surco o Chorrillos no se modelan, así que la betweenness de las vías del
  perímetro queda subestimada. Las métricas por distrito, calculadas en subgrafos recortados,
  sirven para comparar distritos entre sí, no para describir la red conjunta.
- **Supuestos del modelo.** Las velocidades son de flujo libre (sin semáforos ni giros
  prohibidos), el carril del Metropolitano se excluyó (D12) y el ataque dirigido es estático:
  recalcular la betweenness tras cada corte, más costoso, degradaría la red aún más rápido.
- **Sensibilidad a los parámetros.** El porcentaje arterial del top es estable entre los
  umbrales del 1 % y el 10 %, pero la coincidencia entre longitud y tiempo crece con el umbral.
  El umbral de diez nodos para un puente no trivial es una convención, aunque los puentes por
  encima de él son muy pocos con cualquier umbral razonable.
