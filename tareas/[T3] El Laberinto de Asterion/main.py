# FUNDAMENTOS DE PROGRAMACIÓN PARA INGENIERÍA/FUNDAMENTOS DE COMPUTACIÓN Y PROGRAMACIÓN
# SECCIÓN DEL CURSO: 0-C-2
# PROFESOR DE TEORÍA: ALEJANDRO CISTERNA
# PROFESOR DE LABORATORIO: CÉSAR RIVERA
#
# AUTOR
# NOMBRE: Nicolás Lucas Anselmo Valdés Rodríguez
# RUT: 21.756.280-5
# CARRERA: Ingeniería Civil Informática
# Programa que procesa un laberinto a partir de 4 funciones: (1) lo carga, (2) encuentra su entrada, (3) encuentra su salida y (4) muestra el camino a seguir desde la Entrada hasta la Salida



# (1) Cargar laberinto COMPLETADO
def cargar_laberinto(nombre):
  # Entrada: nombre del archivo
  # Proceso: se verifica que la extensión del archivo sea ".lab" para leerlo y guardarlo en laberinto
  # Salida: de leerse el archivo retorna laberinto; caso contrario retorna una lista vacía

  nombree = list(nombre)
  #Se verifica cada caracter de la extensión
  if nombree[-1] == "b" or nombree[-1] == "B":
    if nombree[-2] == "a" or nombree[-2] == "A":
      if nombree[-3] == "l" or nombree[-3] == "L":
        if nombree[-4] == ".":
          with open(nombre,"r") as archivo:
            laberinto = archivo.readlines()
          i = 0
          while i < len(laberinto):
            laberinto[i] = laberinto[i].replace("\n","").split(" ") # Se procesa el texto y se guarda en laberinto
            i += 1
          return laberinto
        else:
          return []
      else:
        return []
    else:
      return []
  else:
    return []

# (2) Encontrar entrada COMPLETADO
def encontrar_entrada(laberinto):
  # Entrada: laberinto como lista
  # Proceso: se buscan las coordenadas de la entrada ("EE") en laberinto
  # Salida: se retornan las coordenadas de la entrada ("EE") en laberinto
  
  m = 0
  while m < len(laberinto):
    j = 0
    while j < len(laberinto[m]):
      if laberinto[m][j] == "EE":
        entrada = [m,j]
        return entrada
      else:
         j += 1
    m += 1

# (3) Encontrar salida COMPLETADO
def encontrar_salida(laberinto):
  # Entrada: laberinto como lista
  # Proceso: se buscan las coordenadas de la salida ("SS") en laberinto
  # Salida: se retornan las coordenadas de la salida ("SS") en laberinto
  m = 0
  while m < len(laberinto):
    j = 0
    while j < len(laberinto[m]):
      if laberinto[m][j] == "SS":
        salida = [m,j]
        return salida
      else:
         j += 1
    m += 1

# (4) Recuperar camino COMPLETADO
def recuperar_camino(laberinto):
  ## CONTIENE 2 SUBFUNCIONES
  # Entrada: laberinto como lista
  # Proceso: se recorre el laberinto, almacenando los movimentos desde la entrada hasta la salida en una lista
  # Salida: se retorna la lista de movimientos desde la entrada hasta la salida

  # Buscar salida y entrada
  def salida_entrada(laberinto):
    ## SUBFUNCIÓN 1
    # Entrada: laberinto como lista
    # Proceso: se busca la salida ("SS") y entrada ("EE") en laberinto
    # Salida: se retornan las coordenadas de la salida ("SS") y entrada ("EE") en laberinto
    
    for m in range(len(laberinto)):
      for j in range(len(laberinto[m])):
        if laberinto[m][j] == "SS":
          salida = (m,j)
        elif laberinto[m][j] == "EE":
          entrada = (m,j)
    return entrada,salida

  # Hacer recorrido
  def recorrido(lab,pos,sal,movs):
    ## SUFUNCIÓN 2
    # Entrada: laberinto como lista, posición, salida, lista de movimientos
    # Proceso: a partir de un diccionario de movimientos, se prueban diferenctes opciones de movimientos en el laberinto ingresado a partir de la posición y se agregan los movimientos válidos a la lista de movimientos
    # Salida: lista de movimientos desde "Entrada" hasta "Salida"
    
    if pos == sal or lab[pos[0]][pos[1]] == "SS": # Se verifica si las coordenadas están en la salida
      movs.append("Salida")
      return movs
    movimientos = {"AR":(-1,0),"AB":(1,0),"DE":(0,1),"IZ":(0,-1)} # Diccionario de movimientos
    for movi, (py,px) in movimientos.items(): # Bucle que se repite para cada movimiento del diccionario
      pos2 = (pos[0]+py,pos[1]+px)
      if 0 <= pos2[0] < len(lab) and 0 <= pos2[1] < len(lab[0]) and lab[pos2[0]][pos2[1]] in {"PP","**","SS"}: # Se verifican las opciones de dentro en la posición nueva dada por la original + la nueva probada desde el diccionario
        if lab[pos2[0]][pos2[1]] == "PP": # En el caso de los portales
          movs.append(movi)
          movs.append("Portal")
          lab[pos[0]][pos[1]] = "NN"
          lab[pos2[0]][pos2[1]] = "NN"
          for m in range(len(lab)):
            for j in range(len(lab[m])):
              if lab[m][j] == "PP":
                pos2 = (m,j)
                lab[m][j] = "NN"
                recorrido(lab,pos2,sal,movs)
        if lab[pos2[0]][pos2[1]] == "**": # En el caso de un movimiento
          movs.append(movi)
          lab[pos[0]][pos[1]] = "NN"
        if lab[pos2[0]][pos2[1]] == "SS": # En el caso de la salida
          movs.append(movi)
          lab[pos[0]][pos[1]] = "NN"
        recorrido(lab,pos2,sal,movs)
        return movs
        
  entrada,salida = salida_entrada(laberinto)
  movs = ["Entrada"]
  camino = recorrido(laberinto,entrada,salida,movs)
  return camino

### FINAL DEL CÓDIGO

##################################################
# CÓDIGO DESECHADO
# Esto correspondía a la parte 4
"""def salida(laberinto):
    m = 0
    while m < len(laberinto):
      j = 0
      while j < len(laberinto[m]):
        if laberinto[m][j] == "SS":
          salidaa = [m,j]
          return salidaa
        else:
           j += 1
      m += 1

  def entrada(laberinto):
    m = 0
    while m < len(laberinto):
      j = 0
      while j < len(laberinto[m]):
        if laberinto[m][j] == "EE":
          entradaa = [m,j]
          return entradaa
        else:
           j += 1
      m += 1

  movs = []
  movs.append("Entrada")

  n = False
  
  def ver(lab,pos,sal,movs,n):
    if pos == sal:
      movs.append("Salida")
      return movs

    x = pos[1]
    y = pos[0]
    
    def arriba(lab,pos,sal,movs,n):
      if lab[y+1][x] == "**":
        pos = [y+1,x]
        lab[y][x] = "##"
        movs.append("AR")
        ver(lab,pos,sal,movs,n)

    def abajo(lab,pos,sal,movs,n):
      try:
        if lab[y-1][x] == "**":
          pos = [y-1,x]
          lab[y][x] = "##"
          movs.append("AB")
          ver(lab,pos,sal,movs,n)
        else:
          arriba(lab,pos,sal,movs,n)
      except IndexError:
        arriba(lab,pos,sal,movs,n)

    def derecha(lab,pos,sal,movs,n):
      try:
        if lab[y][x+1] == "**":
          pos = [y,x+1]
          lab[y][x] = "##"
          movs.append("DE")
          ver(lab,pos,sal,movs,n)
        else:
          abajo(lab,pos,sal,movs,n)
      except IndexError:
        abajo(lab,pos,sal,movs,n)

    def izquierda(lab,pos,sal,movs,n):
      try:
        if lab[y][x-1] == "**":
          pos = [y,x-1]
          lab[y][x] = "##"
          movs.append("IZ")
          ver(lab,pos,sal,movs,n)
        else:
          derecha(lab,pos,sal,movs,n)
      except IndexError:
        derecha(lab,pos,sal,movs,n)

    def p_arr(lab,pos,sal,movs,n):
      try:
        if lab[y+1][x] == "PP":
          lab[y][x] = "##"
          lab[y+1][x] = "##"
          m = 0
          while m < len(lab):
            j = 0
            while j < len(lab[m]):
              if lab[m][j] == "PP":
                pos = [m,j]
              else:
                 j += 1
            m += 1
          movs.append("Portal")
          n = True # Para verificar si ya se pasó por los portales
          ver(lab,pos,sal,movs,n)
        else:
          izquierda(lab,pos,sal,movs,n)
      except IndexError:
        izquierda(lab,pos,sal,movs,n)

    def p_aba(lab,pos,sal,movs,n):
      try:
        if lab[y-1][x] == "PP":
          lab[y][x] = "##"
          lab[y-1][x] = "##"
          m = 0
          while m < len(lab):
            j = 0
            while j < len(lab[m]):
              if lab[m][j] == "PP":
                pos = [m,j]
              else:
                 j += 1
            m += 1
          movs.append("Portal")
          n = True # Para verificar si ya se pasó por los portales
          ver(lab,pos,sal,movs,n)
        else:
          p_arr(lab,pos,sal,movs,n)
      except IndexError:
        p_arr(lab,pos,sal,movs,n)

    def p_der(lab,pos,sal,movs,n):
      try:
        if lab[y][x+1] == "PP":
          lab[y][x] = "##"
          lab[y][x+1] = "##"
          m = 0
          while m < len(lab):
            j = 0
            while j < len(lab[m]):
              if lab[m][j] == "PP":
                pos = [m,j]
              else:
                 j += 1
            m += 1
          movs.append("Portal")
          n = True # Para verificar si ya se pasó por los portales
          ver(lab,pos,sal,movs,n)
        else:
          p_aba(lab,pos,sal,movs,n)
      except IndexError:
        p_aba(lab,pos,sal,movs,n)

    def p_izq(lab,pos,sal,movs,n):
      try:
        if lab[y][x-1] == "PP":
          lab[y][x] = "##"
          lab[y][x-1] = "##"
          m = 0
          while m < len(lab):
            j = 0
            while j < len(lab[m]):
              if lab[m][j] == "PP":
                pos = [m,j]
              else:
                 j += 1
            m += 1
          movs.append("Portal")
          n = True # Para verificar si ya se pasó por los portales
          ver(lab,pos,sal,movs,n)
        else:
          p_der(lab,pos,sal,movs,n)
      except IndexError:
        p_der(lab,pos,sal,movs,n)

    if not n:
      p_izq(lab,pos,sal,movs,n)
    else:
      izquierda(lab,pos,sal,movs,n)

  entr = entrada(laberinto)
  sali = salida(laberinto)
  ver(laberinto,entr,sali,movs,n)"""