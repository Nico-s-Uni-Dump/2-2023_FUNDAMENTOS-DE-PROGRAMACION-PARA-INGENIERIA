def obtener_divisores(n):
  # Entrada: número entero positivo.
  # Proceso: Obtiene todos los divisores del número y los almacena en una lista.
  # Salida: lista de divisores del número de entrada.
  
  divisores = []
  # Bucle que va verificando desde el 1 hasta el mismo número si es divisor o no y luego, de serlo, se agrega a la lista previamente definida.
  for div in range(1,n+1):
    if n % div == 0:
      divisores.append(div)
  return divisores

############################################

def es_perfecto(n):
  # Entrada: número entero positivo.
  # Proceso: obtiene los divisores del número (sin el mismo número), los almacena en una lista y luego se verifica si la suma de ellos es igual al número original ingresado.
  # Salida: si la suma es igual al número ingresado, devuelve True; caso contrario devuelve False.
  
  divisores = []
  # Bucle que obtiene los divisores sin verificar el mismo número ingresado
  for div in range(1,n):
    if n % div == 0:
      divisores.append(div)
  suma = sum(divisores)
  if suma == n:
    return True
  else:
    return False