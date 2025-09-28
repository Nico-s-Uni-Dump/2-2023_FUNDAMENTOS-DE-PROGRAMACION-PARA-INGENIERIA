<p><img src="https://progra-fing-usach.github.io/IMGs/logo-fing.png" alt="LogoUSACH" width="40%" align="right" hspace="10px" vspace="0px"></p>

# 10145 - FUNDAMENTOS DE PROGRAMACIÓN PARA INGENIERÍA
# 10110 - FUNDAMENTOS DE COMPUTACIÓN Y PROGRAMACIÓN

# **TAREA 3**

## INSTRUCCIONES


* La evaluación, como toda actividad calificada del curso, está sujeta a las reglas del [código de honor del curso](https://progra-fing-usach.github.io/2023_2/honor_code). Cualquier falta a ella será sancionada de acuerdo a los procedimientos que ahí se indican.
* La solución debe desarrollarse directa y completamente en Replit y debe entregarse por [CampusVirtual](uvirtual.usach.cl/). Programe todo su código en la plataforma. Si bien no es necesario que su solución pase todos los *test-cases* para entregarse, estos corresponden a un porcentaje de la calificación.
* Durante el período de evaluación, el o la estudiante solo puede resolver dudas con el cuerpo docente del curso, es decir, profesores y coordinadores. Consultar a otras personas, como, por ejemplo: tutores, compañeros de su sección u otra, personas que ya rindieron el curso, etc., se considera como un quiebre de esta regla y significará sanción de nota mínima. Del mismo modo, el uso de tutoriales externos o herramientas de IA se comprenden como un incumplimiento de esta regla.
* La evaluación es de carácter individual. Cualquier indicio de intervención de otra persona será calificado con nota mínima a la evaluación y quedará impedido de rendir cualquier instancia de evaluación optativa.
* La entrega de la solución final debe hacerse en el curso de Campus Virtual en el apartado "EVALUACIONES -> TAREA 3".
* Entregas que se realicen por vías distintas a Campus Virtual serán calificadas con nota mínima. En caso de que la plataforma presente un problema, puede enviar su archivo como respaldo al correo de contacto del profesor de Teoría, y posteriormente subir el archivo a Campus Virtual.
* La subida del archivo es responsabilidad de su autor, por lo que archivos que no estén en el formato estipulado, que vengan corruptos o con problemas para ser leídos, no serán revisados.
* Considere que la evaluación tiene un total de 55 puntos, 30 son por *testcases* y 25 por evaluación humana.

## ENTREGA

Se recibirán soluciones hasta las **12:45 del sábado 2 de diciembre de 2023** en la plataforma Campus Virtual, en el espacio habilitado para ello en la pestaña "EVALUACIONES -> TAREA 3". Se requiere entregar un único archivo `.py` con la solución del problema:

Este debe ser exactamente idéntico al último código enviado en Replit.

Al inicio del archivo `.py`, se debe añadir el siguiente encabezado del programa, con los datos solicitados para identificar su trabajo (rellene el encabezado del programa con sus datos personales en formato IDÉNTICO al indicado en el ejemplo del código a continuación):

```python
# FUNDAMENTOS DE PROGRAMACIÓN PARA INGENIERÍA/FUNDAMENTOS DE COMPUTACIÓN Y PROGRAMACIÓN
# SECCIÓN DEL CURSO: 2-L-1  
# PROFESOR DE TEORÍA: FELIPE ROJAS  
# PROFESOR DE LABORATORIO: CAMILA RAMIREZ
#  
# AUTOR  
# NOMBRE: Juan Carlos Pérez González  
# RUT: 23.345.432-2  
# CARRERA: Ingeniería Civil Mecánica  

```

Para descargar el archivo, en el proyecto vaya al apartado "Files":
![fig1](assets/fig1.png)

Y descargue el archivo en "Download":
![fig2](assets/fig2.png)

# El Laberinto de Asterión

[Asterión](https://en.wikipedia.org/wiki/Minotaur), Señor del Laberinto y cansado de ser tratado como un monstruo, se contactó con [Dédalo](https://es.wikipedia.org/wiki/D%C3%A9dalo), constructor de su hogar, para hacer reformas y volverlo un lugar más agradable, pero sin perder su esencia.

Las modificaciones que pidió surgieron de que estaba aburrido de que su padre lo tratara como una herramienta para mostrar su poder sobre Atenas y, junto a Dédalo, añadieron un par de interruptores al laberinto y lograron que este se reconfigurara constantemente y retaba a las y los jóvenes atenienses sacrificados a encontrar la salida. Sin embargo, para evitar que se perdieran, necesitaba un sistema que pudiese encontrar los movimientos necesarios para salir del laberinto y así informarlos, para ayudar a sus «víctimas».

Hasta ahora, Dédalo tiene un programa que esquematiza el laberinto y lo guarda en archivos de texto, señalando la entrada, salida y el camino a recorrer, por lo que tu deber es crear un programa que siga el recorrido de este archivo y muestre los pasos que hay que dar para encontrar la salida.

## Información en los archivos

Los archivos corresponden a texto plano con extensión `.lab`, donde se construye una grilla en la que cada casilla está separada de las demás con un espacio y tiene un ancho de dos caracteres. Dichos caracteres pueden ser de los siguientes tipos:
- `EE` marca la entrada (una por archivo).
- `SS` marca la salida (una por archivo).
- `PP` marca un portal (ninguno o dos por archivo). Cuando uno se mueve hacia una casilla de portal, aparece por el otro, por lo que un camino puede ir hacia un portal y continuar desde el otro.
- `..` marca espacios libres por los que podría moverse uno dentro del laberinto.
- `##` marca paredes del laberinto.
- `**` marca el camino que se puede recorrer por el laberinto para llegar a la salida.

Por ejemplo, el código 1 muestra un archivo que contendría un camino recto entre la entrada y la salida y el código 2, el mismo laberinto, pero con el camino marcado.

```
EE .. .. .. .. SS
```
***Código 1:** Archivo con un camino recto desde la entrada a la salida.*

```
EE ** ** ** ** SS
```
***Código 2:** Archivo con el recorrido marcado desde la entrada a la salida.*

El código 3, por su parte, muestra un archivo en donde el camino entre entrada y salida está bloqueado por una pared, pero hay un portal que permite pasar desde un lado al otro y está señalado este camino.

```
EE ** ** PP .. ..
## ## ## ## ## ##
SS ** ** PP .. ##
```
***Código 3:** Archivo con un camino que atraviesa un portal*

## Problema

Se te pide construir un programa que, a partir de un archivo de laberinto que sigue las reglas descritas, encuentre el camino que debe seguir una víctima del laberinto para salir de él. Para verificar que el programa funciona correctamente, se evaluarán cuatro funciones.

### Función `cargar_laberinto` (10 puntos)

Esta función (cuya llamada se muestra en el código 4) recibe como entrada un nombre de archivo con su extensión incluida y entrega como salida una lista de listas, donde cada elemento de las sublistas corresponde a una casilla del laberinto, en el orden en que aparecen en el archivo leído. Si el nombre del archivo no es válido (es decir, no tiene la extensión `.lab`), debe entregar una lista vacía como salida.

```python
cargar_laberinto(nombre)
```
***Código 4:** Llamada a la función para cargar el laberinto.*

```python
[["EE", "**", "**", "PP", "..", ".."],
["##", "##", "##", "##", "##", "##"],
["SS", "**", "**", "PP", "..", "##"]]
```
***Código 5:** Ejemplo de salida para un archivo como el del código 3.*

### Funciones `encontrar_entrada` y `encontrar_salida` (3 puntos cada una)

Estas funciones (código 6) toman como entrada un laberinto como el cargado por la función `cargar_laberinto` y entregan como salida la posición de la entrada y salida, respectivamente, como una lista de dos enteros, representando las coordenadas. Por ejemplo, para el archivo del código 3, la entrada estaría en `[0, 0]` y la salida, en `[2, 0]`.

```python
encontrar_entrada(laberinto)
encontrar_salida(laberinto)
```
***Código 6:** Llamadas a la funciones para encontrar entrada y salida del laberinto.*


### Función `recuperar_camino` (14 puntos)

Esta función (código 7), toma como entrada un laberinto como el cargado por la función `cargar_laberinto` y genera la «salida» del programa, es decir, la lista de movimientos a realizar desde la entrada para llegar a la salida del laberinto guardado en el archivo. Como los caminos ya están dados, lo único que debe hacer es determinar hacia dónde debe moverse, para lo que se tiene una lista de movimientos a agregar a la lista:
- `"Entrada"`, para  indicar la entrada. La lista de movimientos **parte** con este.
- `"Salida`, para indicar la salida. La lista de movimientos **termina** con este.
- `"AR"`, para indicar que se debe mover hacia arriba.
- `"AB"`, para indicar que se debe mover hacia abajo.
- `"IZ"`, para indicar que se debe mover hacia la izquierda.
- `"DE"`, para indicar que se debe mover hacia la derecha.
- `"Portal"`, para indicar que se entra en un portal. Entrar y salir de un portal cuenta como un único movimiento.

```python
recuperar_camino(laberinto)
```
***Código 7:** Llamada a la función para encontrar el camino guardado en el archivo.*

El código 8 muestra el ejemplo del recorrido que debe hacerse con el archivo mostrado en el código 3 para salir de allí, que sería la salida que generaría la función.

```python
["Entrada", "DE", "DE", "Portal", "IZ", "IZ", "Salida"]
```

## Consideraciones
- Puede y debería definir todas las funciones auxiliares necesarias para producir un código con una abstracción adecuada y que respete las buenas prácticas.
- Si bien las funciones pedidas, y todas las funciones auxiliares que necesites para resolver el problema, son las necesarias para generar un programa que haga lo pedido, lo que se evaluará con los test cases es la ejecución de las funciones, por lo que no te olvides de comentar (sugerido) o borrar (no sugerido) tu bloque principal para correr los tests.
- El único error de entrada que podría ocurrir es una extensión incorrecta en el nombre de archivo, como se pide para la función `cargar_laberinto`. Todos los archivos válidos vienen sin errores en los laberintos y todos tienen marcado un camino que lleva a la salida.
- La prueba de las funciones no dependen de que tu código pueda cargar el laberinto, es decir, puedes partir con la función que prefieras y probarlas de manera independiente.
- Cada vez que se corran los tests se generarán archivos de laberinto nuevos, aleatorios, por lo que, si quieres mantener un laberinto para hacer tus pruebas y no perderlo al ejecutar los tests, puedes respaldarlo cambiándole la extensión, por ejemplo, a "bak" presionando en los puntos suspensivos al lado del nombre y dando a la opción «Rename».
