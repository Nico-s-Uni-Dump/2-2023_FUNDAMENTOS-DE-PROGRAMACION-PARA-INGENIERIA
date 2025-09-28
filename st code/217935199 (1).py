# FUNDAMENTOS DE PROGRAMACIÓN PARA INGENIERÍA/FUNDAMENTOS DE COMPUTACIÓN Y PROGRAMACIÓN
# SECCIÓN DEL CURSO: 0-L-10 ; 0-E-3
# PROFESOR DE TEORÍA: JAVIER SALAZAR
# PROFESOR DE LABORATORIO: LEONEL GAJARDO MARDONES
#
# AUTOR
# NOMBRE: ENZO RAUL HURTADO CONDORI
# RUT: 21.793.519-9
# CARRERA: Ingeniería Civil MINAS

#creamos una lista con los numeros entregado
numeros = input().split(",")
#declaramos dos variales las cuales su funcion sera contar las crecientes y decrecientes respectivamente
contador_crecientes = 0
contador_decrecientes = 0
#vamos recorriendo numero por numero
for digito in numeros:
  #como no sabemos si el nimero es creciente o dereciente declaramos que ambos son falsas
  creciente = False
  decreciente = False
  k = 0
  while k < len(digito) and k + 1 < len(digito): 
    # si siempre se cumple que el nimero siguiente es mayor entonces el numero es creciente 
    if int(digito[k]) <= int(digito[k+1]):
      creciente = True
    #caso de romperse la condicion anterior entonces el numero no es creciente por lo tanto dejamos de buscar y nos salimos de el ciclo
    else:
      k = len(digito) #nos salimos de el ciclo
      creciente = False
    k = k + 1
  #ahora hacemos los mismo que antes pero para verificar si el numero es decreciente o no
  k = 0
  while  k < len(digito) and k + 1 < len(digito):
    #si siempre se cumple que el numero siguiente es menor a el anterior entonces es decreciente
    if int(digito[k+1]) <= int(digito[k]):
      decreciente = True
    # caso contrario si la condicion se rompe significa que no es decreciente por lo tanto dejamos de comprobar
    else:
      k = len(digito)
      decreciente = False
    k = k + 1
  #finalemnte si el numero es creciente y no es decreciente entonces ese numero es creciente y para eso usamos nuestro contador de crecientes
  if creciente and not decreciente :
    contador_crecientes = contador_crecientes + 1
  #caso contrario si no es creciente y es decreciente entonces este numero es decreciente por lo tanto sumamos 1 a nuestro contador de decreciente
  elif not creciente and decreciente:
    contador_decrecientes = contador_decrecientes + 1
  #en el caso de no ser ni creciente y tampoco decreciente entonces no nos interesa ese numero 

mensaje_crecientes = "crecientes " + str(contador_crecientes)
mensaje_decrecientes = "decrecientes " + str(contador_decrecientes)
print(mensaje_crecientes)
print(mensaje_decrecientes)
  