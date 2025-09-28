# FUNDAMENTOS DE PROGRAMACION PARA INGENIERIA/FUNDAMENTOS DE COMPUTACION Y PROGRAMACION
# SECCION DEL CURSO: 0-L-1
#PROFESOR DE TEORIA: GABRIELA YUPANQUI
#PROFESOR DE LABORATORIO: FELIPE REYES
#
#AUTOR
#NOMBRE: BENJAMIN ALVAREZ LOPEZ
#RUT: 21.208.387-9
#CARRERA: INGENIERIA DE EJECUCION INDUSTRIAL

J = 10
Q = 10
K = 10
#AQUI SE PIDEN LOS DATOS AL USUARIO
datos = input()

#AQUI SE TRASFORMA A LISTA
datos = datos.split(';')

# AQUI CON UN CICLO WHILE SE SEPARA CADA JUGADOR CON SUS CARTAS EN UNA SUBLISTA PARA PODER AGREGARLA A OTRA LISTA MAS GRANDE

i = 0
lista=[]
while i < len(datos):
  sublista=[]
  sublista.append(datos[i])
  lista.append(sublista)
  i = i +1
#  

#AQUI CON UN CICLO FOR SE ACCEDE A CADA SUBLISTA EN LA CUAL ESTA EL JUGADOR CON SUS CARTAS
lista3=[]

for participante in lista:
  i = 1
  sum = 0
  #AQUI CON UN CICLO WHILE SE SUMA CADA VALOR DE LAS CARTAS DE CADA JUGADOR EL CUAL CADA SUMA DE GUARDA DENTRO DE UNA LISTA Y A SU VEZ DE GUARDA DENTRO DE UNA LISTA MAS GRANDE
  lista4= []
  while i < len(participante)-1:
    participante[i] = int(participante[i])
    sum = sum + participante[i]
    i = i +1
  
  lista4.append(sum)
  lista3.append(lista4)
   
#
#aqui con la funcion sort se ordenada de menor a mayor las sumas de las cartas de los jugadores

lista4.sort()






  
  
  



print(lista3)

  