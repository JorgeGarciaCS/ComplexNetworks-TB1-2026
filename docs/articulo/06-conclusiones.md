# 6. Conclusiones

**Hallazgos principales.**

1. La red vial de Miraflores, San Isidro, Surquillo y Barranco tiene un esqueleto de
   corredores críticos centrado en el eje de la avenida Angamos y sus cruces con la Vía
   Expresa, Tomás Marsano y Arequipa. Las intersecciones críticas se concentran en Miraflores
   y Surquillo.
2. La betweenness coincide en su mayor parte con la jerarquía arterial de OSM: el 80.7 %
   <!-- CIFRA: top.pct_arterial_aristas = 80.7 --> de los segmentos críticos es arterial, frente
   al 27.1 % <!-- CIFRA: top.pct_arterial_base_aristas = 27.1 --> de la red. También revela
   corredores no declarados, como la calle Berlín o la avenida Juan de Arona.
3. Ponderar por tiempo de viaje concentra el flujo potencial en las vías rápidas; los rankings
   por longitud y por tiempo coinciden en conjunto, pero no en sus segmentos más críticos.
4. Frente a modelos nulos del mismo tamaño, la red real es más eficiente y mucho menos
   triangulada que un grafo aleatorio espacial, y supera ligeramente a una grilla gracias a sus
   avenidas diagonales y vías rápidas.
5. La red es robusta ante fallas dispersas, pero un ataque sobre sus corredores la degrada
   mucho antes: basta retirar el 10.7 % <!-- CIFRA: cortes.f_mitad.dirigido = 10.7 --> de los
   segmentos de mayor betweenness para reducir su eficiencia a la mitad. Barranco es el
   distrito más vulnerable y Miraflores el más resiliente. No hay puntos únicos de falla
   grandes.

**Implicancias para la gestión del territorio.** Los segmentos críticos por longitud y por
tiempo a la vez son prioritarios para el mantenimiento y para planificar desvíos: una obra
simultánea en varios de ellos tiene un costo para la red mucho mayor que la suma de cortes
aislados. La lista de corredores no arteriales con alta intermediación (`reports/top5_aristas.csv`)
sirve para revisar la clasificación vial y la señalización de calles que ya funcionan como
colectoras. En Barranco, cualquier intervención en sus pocos ejes norte–sur debería
coordinarse con rutas alternativas.

**Trabajos futuros.**

- Ponderar los pares origen–destino por población o por los POI, para pasar del flujo
  potencial uniforme a uno que refleje la demanda.
- Ampliar el área con un buffer de distritos vecinos, para reducir los efectos de borde.
- Simular ataques adaptativos (con betweenness recalculada) y cortes de corredores completos.
- Contrastar los corredores con datos de aforo o de velocidad observada, si están
  disponibles.
