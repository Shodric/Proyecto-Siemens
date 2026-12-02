# **CALCULADORA SOLAR**

*Conoce la producción de ENERGIA SOLAR por provincia, mes y tipo de panel*

[Abrir el notebook de la calculadora](main.ipynb)

> "La energía solar es la única respuesta para que la humanidad alcance la libertad energética." - Elon Musk

-----

Proyecto creado por los estudiantes de Python de la [Fundación Siemens Argentina](https://www.fundacionsiemens.org.ar/).


**Profesora:** [La Maga de Python](https://www.instagram.com/lamagadepython)


**Integrantes:**

[Rodrigo Calderon](https://github.com/Shodric)

[Agustina Micaela Martinez](https://github.com/agustinamicaelamartinez98-spec)

[Gustavo Berton](https://github.com/GbertonAR)

[Agustina Lobo](https://github.com/agustinalobo4139-ops)

[Gustavo Sosa](https://github.com/chustyhh-1727)

-----

## Sobre el proyecto

Siendo estudiantes del curso de Python se nos solicitó realizar el trabajo final en base a una pregunta abierta: *¿Cuánta energía produce un panel solár?*.

Eso nos disparo más preguntas:
- ¿En base a que tipo de panel solar?
- ¿Cuántas horas?
- ¿Cuántos paneles?
- ¿En base a que zona?
- ¿En que mes del año?


Por eso decidimos hacer algo mucho más completo, tomamos los datos de irradiacion solar proporcionados por la [NASA](https://power.larc.nasa.gov/docs/services/api/temporal/climatology/?utm_source=chatgpt.com) para asi poder calcular de forma detallada cuanta irradiacion solar tenemos en cada provincia Argentina por mes.

Con estos datos ahora sí podremos responder todas nuestras preguntas.

------

## Como lo hicimos

### PASO 0

Creamos los objetos auxiliares

- Enums *(Nos ayuda a manipular los datos de una manera regular)*
    - Provincia
    - Mes
- Clases (*(Son los objetos con los que trabajaremos de manera standard)*)
    - Panel
    - Territorio

### PASO 1

Creamos las clases `ResultadoEnergetico` y `ResumenPeriodo` para parsear resultados

#### `ResultadoEnergetico`
Nos ayuda a parsear los resultados de las funciones de `Calcular`.

#### `ResumenPeriodo`
Nos ayuda a parsear los resultados de energia en base al costo y kWh utilizados.


### PASO 2

Creamos `Calcular`, ésta integra todos los métodos provinientes de la clase `Panel` junto con `Territorio` la cual contiene las funciones:

- `por_panel`: Realizar el calculo de los kWh generados.
- `por_area`: Estima los kWh generados por una superficie de paneles según la irradiación del período, la eficiencia y las pérdidas.
- `por_paneles_instalados`: Multiplica la producción estimada por el factor de pérdida.
- `por_consumo`: Cantidad mínima de paneles para cubrir el consumo en el período.
- `por_provincia_mensual`: Producción de N paneles según la irradiación solar diaria de la provincia y el mes.
- `provincia_del_mes`: Devuelve los kWh del mes redondeados a dos decimales.
- `por_provincia_anual`: Producción en un año típico de 365 días.
- `resumen_periodo`: Ajusta el consumo y el costo de un mes de 30 días al período elegido.


### Paso 3

Creamos `Graficador` el cual nos permitira generar graficos personalizados para cada tipo de resultado que estemos buscando, sus funciones son:
- `energia_por_panel`: Grafica la energia que produce cada tipo de panel (con su factor de pérdida).
- `mapa_irradiancia`: Grafica un mapa con la irradiacion de cada provincia (promedio de los meses elegidos).
- `produccion_mensual`: Grafica un mapa de calor de producción estimada por ciudad y mes.
- `resultado`: Resultante de un mes y provincia determinadas en base al consumo costo y cantidad de paneles.

-----

## Resultados

### Energia por panel

![Energia por panel](graficos/energia_por_panel.png)

### Mapa de Irradiancia

![Mapa de Irradiancia](graficos/mapa_irradiancia.png)

### Produccion mensual

![Produccion mensual](graficos/produccion_mensual.png)

### Resultado de la instalación

![Balance de consumo, producción solar, cobertura y ahorro estimado](graficos/resultado.png)

-----

## Conclusiones

Empezamos con una pregunta sencilla: *¿cuánta energía produce un panel solar?* Pero al trabajar con los datos, vimos que la respuesta cambia según el mes, la ubicación, el tipo de panel y la cantidad instalada. O sea, todas las preguntas que nos hicimos al comienzo.
Con la calculadora podemos comparar esos escenarios y estimar cuánto del consumo podría cubrir una instalación solar y con el `Graficador` podemos verlo de manera detallada para poder comprenderlo aun mas.

Siendo estudiantes de Python, el proyecto nos permitió aplicar lo aprendido a un problema concreto: organizar datos y mostrar los resultados con gráficos que se puedan interpretar. Las estimaciones usan los datos de irradiación de las capitales provinciales y sirven para comparar escenarios. La producción de una instalación real también depende de la orientación de los paneles y de las sombras del lugar, pero estos datos nos dieron una perspectiva detallada de la eficiencia real estimada, por eso, una segunda instancia de este proyecto podria contenener mas marcas, modelos y tipos de paneles, traer datos del usuario para saber su ubicacion y determinarlo en tiempo real, ademas de muchas nuevas funciones las cual nos permitan calcular en base a la inclinacion y degradacion del panel.

Fuente de datos https://power.larc.nasa.gov/docs/services/api/temporal/climatology/
