# Guion del video (10 min)

Trabajo Final · Complex Networks 2026-2 · Tema 2: centralidad y corredores críticos.
Se graba **compartiendo pantalla**: la columna "En pantalla" indica qué abrir mientras se habla.
Todas las cifras están ancladas a `reports/cifras.json` (`python scripts/check_cifras.py`). El
texto está calculado a unas 130 palabras por minuto, con pausas para mostrar la pantalla.

**Antes de grabar:** abrir en VS Code (o Jupyter) el repositorio en la rama `tf/hito2`, y dejar
abiertos en pestañas los archivos de cada bloque. Las imágenes están en `docs/img/` y el
artículo en `docs/articulo/articulo.pdf`.

## Reparto

| Bloque | Tiempo | Responsable | En pantalla |
|---|---|---|---|
| 1. Pregunta y motivación | 0:00–1:00 | Jorge | `README.md` |
| 2. Área de estudio y descarga | 1:00–2:30 | Jorge | `notebooks/01_descarga_osm.ipynb` |
| 3. Limpieza del grafo | 2:30–3:30 | Jorge | `notebooks/02_limpieza_y_proyeccion.ipynb`, `docs/decisiones.md` |
| 4. La red en números | 3:30–4:30 | Jose | `fig_distribucion_grado.png`, `notebooks/04_…` |
| 5. Corredores críticos | 4:30–6:15 | Jose | `mapa1`, `notebooks/05_…`, `mapa2` |
| 6. Modelo nulo | 6:15–7:00 | Jose | `notebooks/07_modelo_nulo.ipynb` |
| 7. Resiliencia ante cortes | 7:00–8:45 | Dayana | `fig_curvas_cortes.png`, `mapa3`, `mapa4` |
| 8. Discusión y conclusiones | 8:45–9:40 | Dayana | `docs/articulo/articulo.pdf` (secciones 5 y 6) |
| 9. Reproducibilidad y cierre | 9:40–10:00 | Dayana | Terminal con `check_cifras.py` |

## Texto

### 1. Pregunta y motivación · Jorge · 0:00–1:00

**En pantalla:** `README.md`, en la sección "La red en cifras".

Hola, somos Dayana Kety Gómez Rodriguez, José Javier Villanueva Aramburú y Jorge Rolando Garcia Roca,
y este es nuestro trabajo final de Complex Networks sobre centralidad y corredores críticos de la red vial. Partimos de una pregunta
concreta: en la red vehicular de cuatro distritos de Lima, ¿qué intersecciones y qué tramos
concentran el flujo potencial, y cuánto coinciden con las vías que OpenStreetMap declara
arteriales? Mirar el mapa no basta, porque una avenida ancha no siempre es la que más rutas
sostiene. Por eso modelamos la red como un grafo y medimos la betweenness, la intermediación.
Una aclaración que repetiremos: hablamos de **flujo potencial**, es decir, cuánto se usaría un
tramo si cada intersección enviara un viaje a cada otra por la ruta más corta. No tenemos
datos de aforo, así que no hablamos de tráfico real.

### 2. Área de estudio y descarga · Jorge · 1:00–2:30

**En pantalla:** `notebooks/01_descarga_osm.ipynb`. Bajar por la celda de los polígonos, la
celda de descarga (mostrar el `assert` y su salida) y la celda de metadatos.

El área son Miraflores, San Isidro, Surquillo y Barranco, que suman 26.52 km²
<!-- CIFRA: area.km2 = 26.52 -->. Los elegimos porque forman una trama continua con
morfologías distintas: el centro financiero de San Isidro, el eje comercial de Miraflores, la
trama densa de Surquillo y el tejido histórico de Barranco. Aquí se ve la descarga con OSMnx.
Usamos el tipo de red `drive`, porque estudiamos corredores de tránsito y nos importan los
sentidos de circulación. Y un detalle clave: no descargamos distrito por distrito, sino una
sola red sobre la unión de los cuatro polígonos, para no cortar las vías que cruzan las
fronteras. Resultado: 3 973 intersecciones <!-- CIFRA: red.nodos = 3973 --> y 8 053 tramos
<!-- CIFRA: red.aristas = 8053 -->. Este `assert` comprueba el tamaño mínimo que pide el
enunciado. También descargamos 349 puntos de interés <!-- CIFRA: red.pois = 349 --> que atraen
viajes: hospitales, colegios, universidades y centros comerciales. Este es el único notebook
que se conecta a OpenStreetMap: guarda el grafo, los polígonos y los puntos de interés en la
carpeta `data`, con la fecha de los datos, la consulta exacta, las versiones y el hash. Los
demás notebooks trabajan solo con esos archivos, así que el análisis se reproduce sin volver a
descargar.

### 3. Limpieza del grafo · Jorge · 2:30–3:30

**En pantalla:** `notebooks/02_limpieza_y_proyeccion.ipynb`, en la tabla de faltantes por
distrito y en la salida del componente gigante. Luego, `docs/decisiones.md` (D10 y D12).

Antes de medir, limpiamos. La simplificación de OSMnx eliminó el 76.5 %
<!-- CIFRA: pct.reduccion_nodos_simplify = 76.5 --> de los nodos, que solo dibujaban la curva de
una calle. En esta tabla se ve que OSM está incompleto: al 24.1 %
<!-- CIFRA: pct.sin_maxspeed = 24.1 --> de los tramos les falta la velocidad máxima, y en
Surquillo al 47.9 % <!-- CIFRA: pct.sin_maxspeed.surquillo = 47.9 -->. Esas velocidades las
imputamos con la media observada de cada tipo de vía. Quitamos el carril exclusivo del
Metropolitano, que OSM mete en la red de autos aunque los autos no pueden usarlo, y nos
quedamos con el componente fuertemente conexo gigante, para que entre cualquier par de
intersecciones haya ruta de ida y vuelta: 3 871 nodos <!-- CIFRA: red.nodos_scc = 3871 -->. Cada
decisión, con sus alternativas, está registrada en este archivo. Ahora le paso la palabra a
Jose.

### 4. La red en números · Jose · 3:30–4:30

**En pantalla:** `docs/img/fig_distribucion_grado.png`; luego `notebooks/04_eda_metricas_globales.ipynb`,
en la tabla por distrito.

Gracias, Jorge. Esta es la distribución de grado. Es la de una red espacial típica: el grado
medio es 3.24 <!-- CIFRA: red.k_medio = 3.24 --> y el máximo apenas 6 <!-- CIFRA: red.k_max = 6 -->,
así que no hay hubs como en las redes libres de escala. El 60.5 %
<!-- CIFRA: pct.nodos_grado_3 = 60.5 --> de las intersecciones une tres calles. Para medir
qué tan bien conecta la red usamos la eficiencia global de Latora y Marchiori, normalizada por
la de una red ideal de líneas rectas: la red conjunta llega a 0.709
<!-- CIFRA: red.eficiencia_relativa = 0.709 -->. En esta tabla comparamos los distritos.
Surquillo es el más denso, con 171.7 intersecciones por km²
<!-- CIFRA: red.densidad_intersecciones.surquillo = 171.7 -->. Miraflores es el más eficiente,
con 0.684 <!-- CIFRA: red.eficiencia_relativa.miraflores = 0.684 -->, y Barranco el menos, con
0.62 <!-- CIFRA: red.eficiencia_relativa.barranco = 0.62 -->, porque el acantilado y la quebrada
de Armendáriz limitan sus accesos.

### 5. Corredores críticos · Jose · 4:30–6:15

**En pantalla:** `docs/img/mapa1_corredores_aristas.png`; luego la tabla del top 5 % en
`notebooks/05_centralidades_corredores.ipynb`; luego `docs/img/mapa2_arteriales_vs_criticos.png`.

Ahora el centro del trabajo. Calculamos la betweenness exacta, sin muestreo, de
intersecciones y de tramos, con dos pesos: la distancia y el tiempo de viaje. En este mapa, a
la izquierda por distancia y a la derecha por tiempo. Los dos rankings se parecen en conjunto,
con una correlación de Spearman de 0.811 <!-- CIFRA: corr.spearman_nodos = 0.811 --> en las intersecciones y de
0.81 <!-- CIFRA: corr.spearman_aristas = 0.81 --> en los tramos, pero en la
cima difieren: el 5 % de tramos más críticos con cada peso solo comparte un índice de Jaccard
de 0.298 <!-- CIFRA: corr.jaccard_aristas.q5 = 0.298 -->. Se ve en el mapa: por distancia, el
flujo se reparte entre muchas avenidas paralelas; por tiempo, se concentra en las vías rápidas,
como la Vía Expresa y Tomás Marsano.

En esta tabla están las intersecciones con más intermediación: las cuatro primeras, sobre la avenida Angamos,
en sus cruces con Tomás Marsano, la Vía Expresa y Arequipa. Y en este segundo mapa las
comparamos con la jerarquía de OSM: el 80.7 % <!-- CIFRA: top.pct_arterial_aristas = 80.7 --> de
los tramos críticos son arteriales, en rojo, cuando en toda la red solo lo son el 27.1 %
<!-- CIFRA: top.pct_arterial_base_aristas = 27.1 -->. La betweenness confirma la jerarquía vial,
pero no del todo: los tramos en naranja, como la calle Berlín o la avenida Juan de Arona,
funcionan como corredores sin estar clasificados como avenidas principales. Un resultado que
nos sorprendió: los puntos de interés no explican la centralidad. La correlación es
prácticamente cero, 0.002 <!-- CIFRA: corr.spearman_bc_poi = 0.002 -->, porque los colegios o
clínicas suelen estar en calles locales, no en el cruce de dos avenidas.

### 6. Modelo nulo · Jose · 6:15–7:00

**En pantalla:** `notebooks/07_modelo_nulo.ipynb`, en la tabla de comparación.

Para saber qué rasgos se deben al trazado y no al tamaño, comparamos con dos modelos nulos:
una grilla regular y un grafo aleatorio espacial con los mismos nodos y el mismo número de
aristas, con 30 realizaciones <!-- CIFRA: nulo.R = 30 -->. La red real es más eficiente que el
aleatorio, en su versión no dirigida, 0.8099 <!-- CIFRA: nulo.real.eficiencia_relativa = 0.8099 -->
frente a 0.7516
<!-- CIFRA: nulo.aleatorio.eficiencia_relativa.media = 0.7516 -->, y tiene unas cuatro veces menos
clustering, porque las manzanas son de cuatro lados, no triángulos. Y supera ligeramente a la
grilla gracias a sus diagonales y sus vías rápidas. Dayana sigue con la resiliencia.

### 7. Resiliencia ante cortes · Dayana · 7:00–8:45

**En pantalla:** `docs/img/fig_curvas_cortes.png`; luego `docs/img/mapa3_comparativo_distritos.png`
(panel inferior derecho); luego `docs/img/mapa4_cortes_puentes_poi.png`.

Gracias, Jose. Nos preguntamos qué pasa cuando se cortan vías. Simulamos dos escenarios:
fallas al azar, como accidentes u obras, repetidas 30 veces <!-- CIFRA: cortes.R = 30 -->, y un
ataque dirigido que corta primero los tramos de mayor betweenness. En azul, las fallas, con su
banda de dispersión; en rojo, el ataque. La diferencia es clara: con el ataque, la eficiencia
global cae a la mitad cuando se retira el 10.7 % <!-- CIFRA: cortes.f_mitad.dirigido = 10.7 -->
de los tramos; al azar, hace falta el 15.3 % <!-- CIFRA: cortes.f_mitad.aleatorio.media = 15.3 -->.
La red aguanta los incidentes dispersos, pero depende mucho de sus corredores.

En este panel repetimos la simulación por distrito. Barranco es el más vulnerable: pierde la
mitad de su eficiencia con solo el 7.5 % <!-- CIFRA: cortes.f_mitad.dirigido.barranco = 7.5 --> de
sus tramos, porque depende de pocos ejes norte–sur, como Grau y República de Panamá.
Miraflores es el más resistente, con el 11.7 % <!-- CIFRA: cortes.f_mitad.dirigido.miraflores = 11.7 -->.

En el último mapa, en rojo, el primer 10 % de tramos que corta el ataque; en morado, los
puentes en sentido de teoría de grafos, y en verde azulado, los puentes físicos. Encontramos
155 puentes <!-- CIFRA: cortes.puentes = 155 --> en el grafo, pero casi todos son el final de una
calle sin salida: solo 2 <!-- CIFRA: cortes.puentes_no_triviales = 2 --> aíslan diez o más
intersecciones. Los cruces de la Vía Expresa y de las quebradas son varios y paralelos, así
que ninguno es por sí solo un punto único de falla.

### 8. Discusión y conclusiones · Dayana · 8:45–9:40

**En pantalla:** `docs/articulo/articulo.pdf`, en las secciones 5 y 6.

Todo esto está en el artículo. En síntesis: la red tiene un esqueleto claro de corredores,
centrado en Angamos y sus cruces, y la jerarquía de OSM lo refleja bien, aunque deja fuera
algunas calles que cumplen esa función. Coincide con la teoría de redes espaciales: sin hubs,
casi plana, y frágil ante ataques no por tener nodos muy conectados, sino porque las rutas se
concentran en pocos corredores. Nuestras limitaciones: la betweenness es flujo potencial y no
tráfico; imputamos casi una cuarta parte de las velocidades; y al recortar el área
subestimamos los tramos del borde, por donde salen viajes hacia los distritos vecinos. Como
trabajo futuro, ponderar los viajes por población o por los puntos de interés.

### 9. Reproducibilidad y cierre · Dayana · 9:40–10:00

**En pantalla:** terminal con la salida de `python scripts/check_cifras.py`.

Finalmente, todo es reproducible: cada cifra que mostramos sale del código, y este script lo
comprueba. Gracias por su atención.
