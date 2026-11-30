# Guion de la exposición en clase (10 min)

> **BORRADOR.** Se ajusta cuando esté el PPT de Dayana: el orden de las diapositivas, los
> tiempos y el texto final dependen de él. La tabla "Contenido de las diapositivas" es solo una
> propuesta de base. A unas 140 palabras por minuto, el texto actual dura menos de 8 minutos:
> el resto queda para pausas, cambios de diapositiva y transiciones.

Trabajo Final · Complex Networks 2026-2 · Tema 2: centralidad y corredores críticos.
Todas las cifras están ancladas a `reports/cifras.json` (`python scripts/check_cifras.py`).
El texto está pensado para decirse a unas 140 palabras por minuto; los tiempos de cada bloque
suman 10 minutos.

## Reparto

| Bloque | Tiempo | Responsable | Diapositivas |
|---|---|---|---|
| 1. Pregunta y motivación | 0:00–0:45 | Jorge | D1–D2 |
| 2. Área de estudio y datos | 0:45–2:00 | Jorge | D3 |
| 3. Calidad y limpieza del grafo | 2:00–3:00 | Jorge | D4 |
| 4. La red en números | 3:00–4:00 | Jose | D5 |
| 5. Corredores críticos | 4:00–5:45 | Jose | D6–D7 |
| 6. Modelo nulo | 5:45–6:30 | Jose | D8 |
| 7. Resiliencia ante cortes | 6:30–8:15 | Dayana | D9–D11 |
| 8. Discusión y limitaciones | 8:15–9:30 | Dayana | D12 |
| 9. Conclusiones | 9:30–10:00 | Dayana | D13 |

## Contenido de las diapositivas (para el PPT)

Las imágenes están en `docs/img/`. Las cifras de cada diapositiva son las del guion de abajo.

| Diap. | Título | Contenido |
|---|---|---|
| D1 | Corredores críticos de flujo potencial en Miraflores, San Isidro, Surquillo y Barranco | Título, equipo, curso y periodo |
| D2 | La pregunta | "¿Qué intersecciones y segmentos concentran el flujo potencial, y cuánto coinciden con las vías arteriales de OSM?" · Betweenness = flujo potencial, no tráfico |
| D3 | Área y datos | Mapa de los 4 distritos (puede ser `mapa2_arteriales_vs_criticos.png` recortado o el contorno de `mapa3`) · área, nodos, aristas, POI · "una sola red sobre la unión de los polígonos" |
| D4 | Calidad y limpieza | Simplificación (antes/después) · % sin `maxspeed` (total y Surquillo) · SCC gigante · exclusión del carril del Metropolitano · datos congelados en `data/` |
| D5 | La red en números | `fig_distribucion_grado.png` · grado medio, eficiencia relativa · Tabla 1 resumida (densidad de intersecciones y eficiencia por distrito) |
| D6 | Corredores: longitud frente a tiempo | `mapa1_corredores_aristas.png` · Spearman y Jaccard |
| D7 | Corredores frente a la jerarquía de OSM | `mapa2_arteriales_vs_criticos.png` · % arterial del top frente a la red · las 3 primeras intersecciones (Tabla 2) |
| D8 | Modelo nulo | Tabla 3 resumida: red real, grilla y aleatorio espacial (clustering, eficiencia, circuity de rutas) |
| D9 | Cortes de vía | `fig_curvas_cortes.png` · 10.7 % <!-- CIFRA: cortes.f_mitad.dirigido = 10.7 --> frente a 15.3 % <!-- CIFRA: cortes.f_mitad.aleatorio.media = 15.3 --> |
| D10 | Resiliencia por distrito | `mapa3_comparativo_distritos.png` (panel inferior derecho) o Tabla 4 |
| D11 | Puntos únicos de falla | `mapa4_cortes_puentes_poi.png` · puentes totales y no triviales |
| D12 | Discusión y limitaciones | 4 viñetas: territorio, teoría, OSM, efectos de borde |
| D13 | Conclusiones | 3 viñetas y "gracias" |

## Texto

### 1. Pregunta y motivación · Jorge · 0:00–0:45 · D1–D2

Buenos días. Somos Dayana Kety Gómez Rodriguez, José Javier Villanueva Aramburú y Jorge Rolando Garcia Roca,
y trabajamos el tema de centralidad y corredores críticos de la red vial. Nuestra pregunta es: ¿qué intersecciones y qué tramos
concentran el flujo potencial de la red vehicular de cuatro distritos de Lima, y cuánto
coinciden con las vías que OpenStreetMap declara arteriales? Ojo con una palabra: hablamos de
**flujo potencial**, es decir, cuánto se usaría un tramo si cada intersección enviara un viaje
a cada otra por la ruta más corta. No tenemos datos de aforo, así que no hablamos de tráfico
real.

### 2. Área de estudio y datos · Jorge · 0:45–2:00 · D3

Estudiamos Miraflores, San Isidro, Surquillo y Barranco: 26.52 km² <!-- CIFRA: area.km2 = 26.52 -->
de trama continua, con morfologías distintas, desde el centro financiero de San Isidro hasta el
tejido histórico de Barranco. Descargamos la red con OSMnx en modo `drive`, porque nos
interesan los corredores de tránsito y los sentidos de circulación. Un detalle importante: no
descargamos distrito por distrito, sino **una sola red sobre la unión de los cuatro
polígonos**, para no cortar las vías que cruzan las fronteras. El grafo tiene 3 973
intersecciones <!-- CIFRA: red.nodos = 3973 --> y 8 053 segmentos <!-- CIFRA: red.aristas = 8053 -->,
por encima del mínimo del enunciado. Además integramos 349 puntos de interés
<!-- CIFRA: red.pois = 349 -->: hospitales, colegios, universidades y centros comerciales,
asociados a la intersección más cercana. Todo quedó guardado en el repositorio con su fecha,
su consulta y su hash, así que el análisis se reproduce sin volver a descargar.

### 3. Calidad y limpieza del grafo · Jorge · 2:00–3:00 · D4

Antes de medir, limpiamos. La simplificación de OSMnx eliminó el 76.5 %
<!-- CIFRA: pct.reduccion_nodos_simplify = 76.5 --> de los nodos, que solo dibujaban la curva de
una calle. OSM es colaborativo y está incompleto: al 24.1 % <!-- CIFRA: pct.sin_maxspeed = 24.1 -->
de los tramos les falta la velocidad máxima, y en Surquillo casi a la mitad, el 47.9 %
<!-- CIFRA: pct.sin_maxspeed.surquillo = 47.9 -->. Esas velocidades las imputamos con la media
observada de cada tipo de vía. También quitamos el carril exclusivo del Metropolitano, que OSM
incluye en la red de autos, y nos quedamos con el componente fuertemente conexo gigante, para
que entre cualquier par de intersecciones haya ruta de ida y vuelta: 3 871 nodos
<!-- CIFRA: red.nodos_scc = 3871 -->, el 97.4 % <!-- CIFRA: pct.nodos_en_scc = 97.4 --> de la red.
Todo se proyectó a coordenadas métricas antes de calcular. Le paso la palabra a Jose.

### 4. La red en números · Jose · 3:00–4:00 · D5

Gracias. Primero, cómo es la red. Es una red espacial típica: el grado medio es 3.24
<!-- CIFRA: red.k_medio = 3.24 --> y el máximo apenas 6 <!-- CIFRA: red.k_max = 6 -->, así que no
hay hubs como en las redes libres de escala. El 60.5 % <!-- CIFRA: pct.nodos_grado_3 = 60.5 -->
de las intersecciones une tres calles. Usamos la eficiencia global de Latora y Marchiori,
normalizada por la de una red ideal de líneas rectas: la red conjunta llega a 0.709
<!-- CIFRA: red.eficiencia_relativa = 0.709 -->. Por distrito, Surquillo es el más denso, con
171.7 intersecciones por km² <!-- CIFRA: red.densidad_intersecciones.surquillo = 171.7 -->;
Miraflores es el más eficiente, con 0.684 <!-- CIFRA: red.eficiencia_relativa.miraflores = 0.684 -->,
y Barranco el menos, con 0.62 <!-- CIFRA: red.eficiencia_relativa.barranco = 0.62 -->, porque lo
limitan el acantilado y la quebrada.

### 5. Corredores críticos · Jose · 4:00–5:45 · D6–D7

Ahora el centro del trabajo. Calculamos la betweenness exacta, sin muestreo, de nodos y de
tramos, con dos pesos: la distancia y el tiempo de viaje. Los dos rankings se parecen en
conjunto, con una correlación de Spearman de 0.811 <!-- CIFRA: corr.spearman_nodos = 0.811 --> en las intersecciones y de
0.81 <!-- CIFRA: corr.spearman_aristas = 0.81 --> en los tramos,
pero en la cima difieren: el 5 % de tramos más críticos por distancia y por tiempo solo
comparte un índice de Jaccard de 0.298 <!-- CIFRA: corr.jaccard_aristas.q5 = 0.298 -->. En el
mapa se ve por qué: por distancia, el flujo se reparte entre muchas avenidas paralelas; por
tiempo, se concentra en las vías rápidas, como la Vía Expresa y Tomás Marsano.

Las cuatro intersecciones con más intermediación están sobre la avenida Angamos, en sus cruces con
Tomás Marsano, la Vía Expresa y Arequipa. Comparando con OSM, el 80.7 %
<!-- CIFRA: top.pct_arterial_aristas = 80.7 --> de los tramos críticos son arteriales, cuando en
toda la red solo lo son el 27.1 % <!-- CIFRA: top.pct_arterial_base_aristas = 27.1 -->. O sea,
la betweenness confirma la jerarquía vial, pero no del todo: los tramos naranja del mapa son
calles como Berlín o Juan de Arona, que funcionan como corredores sin estar clasificadas como
avenidas principales. Un resultado que nos sorprendió: los puntos de interés no explican la
centralidad; la correlación es prácticamente cero, 0.002 <!-- CIFRA: corr.spearman_bc_poi = 0.002 -->.

### 6. Modelo nulo · Jose · 5:45–6:30 · D8

Para saber qué se debe al trazado, comparamos con dos modelos nulos del mismo tamaño: una
grilla regular y un grafo aleatorio espacial con los mismos nodos y aristas. La red real es más
eficiente que el aleatorio, en su versión no dirigida, 0.8099
<!-- CIFRA: nulo.real.eficiencia_relativa = 0.8099 --> frente
a 0.7516 <!-- CIFRA: nulo.aleatorio.eficiencia_relativa.media = 0.7516 -->, y tiene cuatro veces
menos clustering, porque las manzanas son de cuatro lados, no triángulos. Y supera levemente a
la grilla gracias a sus diagonales y vías rápidas. Dayana sigue con la resiliencia.

### 7. Resiliencia ante cortes · Dayana · 6:30–8:15 · D9–D11

Gracias. Nos preguntamos qué pasa si se cortan vías. Simulamos dos escenarios: fallas al azar,
como accidentes u obras, repetidas 30 veces <!-- CIFRA: cortes.R = 30 -->, y un ataque dirigido
que corta primero los tramos de mayor betweenness. La diferencia es grande: con el ataque, la
eficiencia global cae a la mitad cuando se retira el 10.7 %
<!-- CIFRA: cortes.f_mitad.dirigido = 10.7 --> de los tramos; al azar, hace falta el 15.3 %
<!-- CIFRA: cortes.f_mitad.aleatorio.media = 15.3 -->. La red aguanta los incidentes dispersos,
pero depende de sus corredores.

Por distrito, Barranco es el más vulnerable: pierde la mitad de su eficiencia con solo el
7.5 % <!-- CIFRA: cortes.f_mitad.dirigido.barranco = 7.5 --> de sus tramos, porque depende de
pocos ejes norte–sur, como Grau y República de Panamá. Miraflores es el más resistente, con el
11.7 % <!-- CIFRA: cortes.f_mitad.dirigido.miraflores = 11.7 -->.

¿Y los puntos únicos de falla? Encontramos 155 puentes <!-- CIFRA: cortes.puentes = 155 --> en
sentido de grafos, pero casi todos son el final de una calle sin salida; solo 2
<!-- CIFRA: cortes.puentes_no_triviales = 2 --> aíslan diez o más intersecciones. Los cruces de la
Vía Expresa y de las quebradas son varios y paralelos: ninguno es, por sí solo, un punto único
de falla.

### 8. Discusión y limitaciones · Dayana · 8:15–9:30 · D12

¿Qué significa todo esto? Primero, la red tiene un esqueleto claro de corredores, y la
jerarquía de OSM lo refleja bien, aunque deja fuera algunas calles que cumplen esa función.
Segundo, coincide con la teoría de redes espaciales: sin hubs, casi plana, y frágil ante
ataques no por tener nodos muy conectados, sino porque las rutas se concentran en pocos
corredores. Tercero, las limitaciones: la betweenness es flujo potencial, no tráfico;
imputamos casi una cuarta parte de las velocidades; y al recortar el área subestimamos los
tramos del borde, por donde salen viajes hacia los distritos vecinos.

### 9. Conclusiones · Dayana · 9:30–10:00 · D13

En resumen: Angamos y sus cruces son el núcleo de la red; las arteriales de OSM explican la
mayoría de los corredores, pero no todos; y basta cortar unos pocos corredores para degradar
la red mucho más que con fallas al azar. Todo el análisis es reproducible desde el repositorio.
Gracias, quedamos atentos a sus preguntas.

## Preguntas probables

| Pregunta | Responde | Respuesta corta |
|---|---|---|
| ¿Por qué cuatro distritos y no solo Miraflores? | Jorge | Miraflores solo no llegaba al mínimo de nodos y aristas. Con los cuatro se supera con margen y se comparan morfologías distintas (D1). |
| ¿Por qué `drive` y no `walk`? | Jorge | El tema es de corredores de tránsito; el enunciado pide `drive` para temas de tránsito, y los sentidos (`oneway`) cambian las rutas (D2). |
| ¿Cómo trataron los faltantes de `maxspeed`? | Jorge | Con la media observada por tipo de vía (`ox.add_edge_speeds`), no con valores inventados. El % de velocidades imputadas está reportado (D6). |
| ¿Por qué quitaron el Metropolitano? | Jorge | Su carril es `access=no`: los autos no pueden usarlo. Si se deja, las rutas más cortas "usan" el carril del bus (D12). |
| ¿La betweenness es exacta o aproximada? | Jose | Exacta, sin muestreo `k`: con este tamaño cada cálculo tarda pocos minutos (D5). |
| ¿Betweenness alta significa congestión? | Jose | No. Es flujo potencial con demanda uniforme; sin aforos no se puede hablar de tráfico real. |
| ¿Por qué comparar longitud y tiempo? | Jose | La longitud refleja la geometría y el tiempo la jerarquía vial. Un corredor crítico con los dos pesos es más robusto (D4). |
| ¿Por qué los POI no se relacionan con la centralidad? | Jose | La betweenness asume que todos viajan a todos; los colegios o clínicas suelen estar en calles locales, no en el cruce de dos avenidas. Para medirlo habría que ponderar los viajes por los POI. |
| ¿Por qué el grafo dirigido y no el no dirigido? | Jose | Para rutas usamos el dirigido (respeta `oneway`); para grado, clustering y puentes, el no dirigido (D3). |
| ¿Qué modelo nulo usaron y por qué? | Jose | Grilla regular y grafo aleatorio espacial sobre la triangulación de Delaunay: ambos son planos y espaciales, como una red vial; Erdős–Rényi no lo es (D8). |
| ¿Por qué cortar aristas y no nodos? | Dayana | Un corte de vía cierra un tramo, no una intersección entera (D9). |
| ¿El ataque es estático o recalculado? | Dayana | Estático: el orden se calcula una vez. Recalcular tras cada corte sería más costoso y degradaría la red aún más rápido, así que nuestro resultado es conservador. |
| ¿Por qué los puentes físicos no son puntos únicos de falla? | Dayana | Porque cada barrera (Vía Expresa, quebradas) tiene varios cruces paralelos: ninguno desconecta la red por sí solo. |
| ¿Qué es el efecto de borde? | Dayana | Las rutas que salen hacia Lince, Surco o Chorrillos no se modelan, así que los tramos del perímetro quedan subestimados. Se reduciría con un buffer de distritos vecinos. |
| ¿Cómo se reproduce el trabajo? | Jose | `python scripts/ejecutar_todo.py --desde 02` desde los datos guardados; `check_cifras.py` comprueba que cada cifra del artículo sale del código. |
