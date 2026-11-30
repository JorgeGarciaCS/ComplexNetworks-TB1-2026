# Corredores críticos de flujo potencial en la red vial de Miraflores, San Isidro, Surquillo y Barranco (Lima): centralidad de intermediación, modelos nulos y cortes de vía con OpenStreetMap

**Autores:** Dayana Kety Gómez Rodriguez, José Javier Villanueva Aramburú y Jorge Rolando Garcia Roca. Universidad Peruana de Ciencias Aplicadas
(UPC), Escuela de Ciencias de la Computación. Curso Complex Networks (1ACC0202), periodo
2026-2.

## Resumen

¿Qué intersecciones y segmentos concentran el flujo potencial de la red vial de cuatro
distritos contiguos de Lima, y cuánto coinciden con las vías que OpenStreetMap (OSM) declara
arteriales? Construimos con OSMnx la red vehicular de Miraflores, San Isidro, Surquillo y
Barranco como un solo grafo dirigido y ponderado de 26.52 km² <!-- CIFRA: area.km2 = 26.52 -->:
3 973 intersecciones <!-- CIFRA: red.nodos = 3973 --> y 8 053 segmentos
<!-- CIFRA: red.aristas = 8053 -->, proyectado a un CRS métrico e integrado con 349 puntos de
interés <!-- CIFRA: red.pois = 349 -->. Calculamos de forma exacta la betweenness de nodos y de
aristas por longitud y por tiempo de viaje, métricas globales y locales por distrito, una
comparación con dos modelos nulos espaciales y una simulación de cortes de vía. Ambos rankings
de betweenness coinciden en lo grueso (Spearman 0.811 <!-- CIFRA: corr.spearman_nodos = 0.811 --> en nodos),
pero solo comparten una parte de sus segmentos críticos. El 80.7 %
<!-- CIFRA: top.pct_arterial_aristas = 80.7 --> de los segmentos críticos por longitud son
arteriales, frente al 27.1 % <!-- CIFRA: top.pct_arterial_base_aristas = 27.1 --> de la red, y
el eje de la avenida Angamos con la Vía Expresa y Tomás Marsano concentra las intersecciones de
mayor intermediación. La red es más eficiente y menos agrupada que un grafo aleatorio espacial
equivalente. Retirar el 10.7 % <!-- CIFRA: cortes.f_mitad.dirigido = 10.7 --> de los segmentos
de mayor betweenness reduce la eficiencia global a la mitad, frente al 15.3 %
<!-- CIFRA: cortes.f_mitad.aleatorio.media = 15.3 --> en fallas aleatorias; Barranco es el
distrito más vulnerable. La red no tiene puntos únicos de falla grandes, pero su desempeño
depende de pocos corredores arteriales. Estos resultados describen flujo potencial, no tráfico
observado.

**Palabras clave:** redes complejas; grafos espaciales; centralidad de intermediación;
OpenStreetMap; resiliencia vial.
