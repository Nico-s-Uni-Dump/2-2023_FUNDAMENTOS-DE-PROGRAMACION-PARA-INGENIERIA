![logo](./assets/logo_usach.png)

**Aclaración:** El siguiente ejercicio tiene como objetivo entender el formato de los test de la Tarea 1 y no busca reflejar necesariamente la dificultad de la evaluación. Si quiere practicar con ejercicio al nivel de las Tareas, intente desarrollar el ejercicio: **"Práctica para Tarea"**

# ÁREA DE UN CILINDRO

Se necesita crear un programa que calcule el área de un cilindro a partir de su altura y el radio de su base.

## Entradas

Se debe solicitar la altura y el radio de la base del cilindro con los mensajes `"Ingrese la altura del cilindro: "` y `"Ingrese el radio de la base del cilindro: "`, respectivamente. Note que en ambos casos hay un espacio después del dos puntos.
```
Ingrese la altura del cilindro: <número>
Ingrese el radio de la base del cilindro: <número>
```

## Salida

Con el fín de que pueda obtener puntajes parciales el ejercicio se ha dividido en 3 partes. Cada una posee Test específicos para esa etapa del problema. Si usted supera todos los test marcados como Test 10 obtiene 10 puntos, si supera todos los Test marcados como Test 20 obtiene 20 puntos y si supera todos los Test marcados con Test 30 obtiene 30 puntos.

Dada las salidas solicitadas en cada uno de los conjuntos de test solo podrá pasar uno de los 3 grupos. Es usted quien decide hasta que punto del problema logró llegar y qué puntaje es al que aspira.


### SALIDA PARA OBTENER 10 pts
Debe mostrar el mensaje `"(TEST 10pts)"` y entregar únicamente el cálculo del área de la base del cilindro, con el mensaje `"El área de la base del cilindro es:"`
```
(TEST 10pts)
El área de la base del cilindro es: <resultado>
```

### SALIDA PARA OBTENER 20 pts
Debe mostrar el mensaje `"(TEST 20pts)"` y entregar el cálculo del área de la base y del manto del cilindro, con los mensajes `"El área de la base del cilindro es:"` y `"El área del manto del cilindro es:"`
```
(TEST 20pts)
El área de la base del cilindro es: <resultado>
El área del manto del cilindro es: <resultado>
```


### SALIDA PARA OBTENER 30 pts
Debe mostrar el mensaje `"(TEST 30pts)"` y entregar el cálculo del área de la base y del manto del cilindro, con los mensajes `"El área del cilindro es:"`
```
(TEST 30pts)
El área del cilindro es: 1657.92
```


## Consideraciones o Restricciones
- Utilice 3.14 como valor para PI.
- Manto es el nombre de la cara lateral del cilindro cuando este se encuentra apoyado en su base circular.


## Ejemplo
Entrada:
```
Ingrese la altura del cilindro: 10
Ingrese el radio de la base del cilindro: 12
```

Salida esperada para los TEST 10.x (10 pts):
```
(TEST 10pts)
El área de la base del cilindro es: 452.16
```

Salida esperada para los TEST 20.x (20 pts):
```
(TEST 20pts)
El área de la base del cilindro es: 452.16
El área del manto del cilindro es: 753.6
```

Salida esperada para los TEST 30.x (30 pts):
```
(TEST 30pts)
El área del cilindro es: 1657.92
```

