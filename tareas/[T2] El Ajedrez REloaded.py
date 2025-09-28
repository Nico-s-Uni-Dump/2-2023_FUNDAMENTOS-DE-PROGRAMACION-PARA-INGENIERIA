# FUNDAMENTOS DE PROGRAMACIÓN PARA INGENIERÍA/FUNDAMENTOS DE COMPUTACIÓN Y PROGRAMACIÓN
# SECCIÓN DEL CURSO: 0-C-2
# PROFESOR DE TEORÍA: ALEJANDRO CISTERNA
# PROFESOR DE LABORATORIO: CÉSAR RIVERA
#
# AUTOR
# NOMBRE: Nicolás Lucas Anselmo Valdés Rodríguez
# RUT: 21.756.280-5
# CARRERA: Ingeniería Civil Informática
# Programa que se encarga de la implementación propia del ajedrez y que: (1) Valida si una casilla existe en el tablero o no; (2) Entrega un tablero con las piezas ubicadas; (3) Revisa si el estado del tablero es válido, es decir, si la cantidad de piezas y sus posiciones son válidas y viables para un juego de ajedrez; (4) Revisa el estado de la partida, es decir, si hay algún rey amenazado en un punto del juego.


# FUNCIÓN (1)
def validar_posicion(pos, tablero):
  # Entrada: posición (columna y fila) y un tablero
  # Proceso: verifica si la posición está en el tablero, está en el tablero pero está ocupada, o si la posición esá fuera del tablero
  # Salida: 0 si la posición está en el tablero; 1 si la posición está en el tablero pero está ocupada; -1 si la posición está fuera del tablero

  # Este bloque cambia la posición ingresada en coordenadas x e y por separado, dependiendo de cada caso y, en el caso de que sea fuera de rango, se le asigna un valor de 9999 para hacer obvia la comprobación siguiente
  posx = int(pos[-1])
  if posx == 8:
    posx = 0
  elif posx == 7:
    posx = 1
  elif posx == 6:
    posx = 2
  elif posx == 5:
    posx = 3
  elif posx == 4:
    posx = 4
  elif posx == 3:
    posx = 5
  elif posx == 2:
    posx = 6
  elif posx == 1:
    posx = 7
  else:
    posx = 9999
  if pos[0].lower() == "a":
    posy = 0
  elif pos[0].lower() == "b":
    posy = 1
  elif pos[0].lower() == "c":
    posy = 2
  elif pos[0].lower() == "d":
    posy = 3
  elif pos[0].lower() == "e":
    posy = 4
  elif pos[0].lower() == "f":
    posy = 5
  elif pos[0].lower() == "g":
    posy = 6
  elif pos[0].lower() == "h":
    posy = 7
  else:
    posy = 9999

  # Verifica que las coordenadas estén dentro del rango del tablero o no lo estén y si en el tablero está ocupada la posición; retorna 0, 1 o -1 dependiendo del caso
  if 0 <= posx <= 7 and 0 <= posy <= 7:
    if "  " in tablero[posx][posy]:
      return 0
    else:
      return 1
  else:
    return -1

# FUNCIÓN (2)
def entregar_tablero(piezas):
  # Entrada: string con piezas que se deben ubicar en el tablero
  # Proceso: se añaden las piezas del string a un tablero vacío, ignorando las que vengan con un caracter erróneo y considerando siempre la primera pieza ingresada en el caso de ue sean 2 piezas para una misma casilla del tablero
  # Salida: tablero con las piezas incorporadas

  # Tablero vacío
  tablero = [["  ", "  ", "  ", "  ", "  ","  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ","  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ","  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ","  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ","  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ","  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ","  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ","  ", "  ", "  "]]
  
  piezas = piezas.split(",")

  # Se obtienen las coordenadas de las piezas ingresadas
  for pieza in piezas:
    posx = int(pieza[-1])
    if posx == 8:
      posx = 0
    elif posx == 7:
      posx = 1
    elif posx == 6:
      posx = 2
    elif posx == 5:
      posx = 3
    elif posx == 4:
      posx = 4
    elif posx == 3:
      posx = 5
    elif posx == 2:
      posx = 6
    elif posx == 1:
      posx = 7
    else:
      posx = 9999
    if pieza[2].lower() == "a":
      posy = 0
    elif pieza[2].lower() == "b":
      posy = 1
    elif pieza[2].lower() == "c":
      posy = 2
    elif pieza[2].lower() == "d":
      posy = 3
    elif pieza[2].lower() == "e":
      posy = 4
    elif pieza[2].lower() == "f":
      posy = 5
    elif pieza[2].lower() == "g":
      posy = 6
    elif pieza[2].lower() == "h":
      posy = 7
    else:
      posy = 9999
    
    # Si las coordenadas están dentro del rango, se añaden al tablero y si ya está usada la casilla o está mal escrito algo se mantiene la casilla en el mismo estado
    if 0 <= posx <= 7 and 0 <= posy <= 7:
      piezaNueva = pieza[:-2]
      if piezaNueva[0].lower() not in "nb" or piezaNueva[1].lower() not in "ptcadr":
        tablero[posx][posy] == tablero[posx][posy]
      else:
        if tablero[posx][posy] != "  ":
          tablero[posx][posy] = tablero[posx][posy]
        else:
          tablero[posx][posy] = piezaNueva
    else:
      tablero = tablero
  return tablero

# FUNCIÓN (3)
def es_valido(tablero):
  # Entrada: tablero con piezas con el que se debe trabajar
  # Proceso: se verifica si el tablero entregado corresponde o no a un tablero válido
  # Salida: se devuelve True en el caso de que el tablero sea válido y False en el caso de que el tablero sea inválido

  # Diccionarios donde se irán contando los totales y las piezas presentes en el tablero por cada color
  conteodeBlancas = {"TT": 0,"P": 0,"T": 0,"C": 0,"A": 0,"D": 0,"R": 0}
  conteodeNegras = {"TT": 0,"P": 0,"T": 0,"C": 0,"A": 0,"D": 0,"R": 0}

  # Valida si los alfiles negros están en posiciones válidas
  i = 0
  while i < 8:
    j = 0
    while j < 8:
      x = 0
      while x < 8:
        m = 0
        while m < 8:
          if i == x and j == m:
            m += 2
          else:
            if "NA" in tablero[i][j] and "NA" in tablero[x][m]:
              return False
          m += 2
        x += 2
      j += 2
    i += 2
  i = 1
  while i < 8:
    j = 1
    while j < 8:
      x = 1
      while x < 8:
        m = 1
        while m < 8:
          if i == x and j == m:
            m += 2
          else:
            if "NA" in tablero[i][j] and "NA" in tablero[x][m]:
              return False
          m += 2
        x += 2
      j += 2
    i += 2
  i = 0
  while i < 8:
    j = 1
    while j < 8:
      x = 0
      while x < 8:
        m = 1
        while m < 8:
          if i == x and j == m:
            m += 2
          else:
            if "NA" in tablero[i][j] and "NA" in tablero[x][m]:
              return False
          m += 2
        x += 2
      j += 2
    i += 2
  i = 1
  while i < 8:
    j = 0
    while j < 8:
      x = 1
      while x < 8:
        m = 0
        while m < 8:
          if i == x and j == m:
            m += 2
          else:
            if "NA" in tablero[i][j] and "NA" in tablero[x][m]:
              return False
          m += 2
        x += 2
      j += 2
    i += 2

  # Valida si los alfiles blancos están en posiciones válidas
  i = 0
  while i < 8:
    j = 0
    while j < 8:
      x = 0
      while x < 8:
        m = 0
        while m < 8:
          if i == x and j == m:
            m += 2
          else:
            if "BA" in tablero[i][j] and "BA" in tablero[x][m]:
              return False
          m += 2
        x += 2
      j += 2
    i += 2
  i = 1
  while i < 8:
    j = 1
    while j < 8:
      x = 1
      while x < 8:
        m = 1
        while m < 8:
          if i == x and j == m:
            m += 2
          else:
            if "BA" in tablero[i][j] and "BA" in tablero[x][m]:
              return False
          m += 2
        x += 2
      j += 2
    i += 2
  i = 0
  while i < 8:
    j = 1
    while j < 8:
      x = 0
      while x < 8:
        m = 1
        while m < 8:
          if i == x and j == m:
            m += 2
          else:
            if "BA" in tablero[i][j] and "BA" in tablero[x][m]:
              return False
          m += 2
        x += 2
      j += 2
    i += 2
  i = 1
  while i < 8:
    j = 0
    while j < 8:
      x = 1
      while x < 8:
        m = 0
        while m < 8:
          if i == x and j == m:
            m += 2
          else:
            if "BA" in tablero[i][j] and "BA" in tablero[x][m]:
              return False
          m += 2
        x += 2
      j += 2
    i += 2

  # Verifica si los peones están solo por debajo de la primera fila
  for verificacion in tablero[0]:
    if "p" in verificacion.lower():
      return False
  # Suma los totales de las piezas
  for fila in tablero:
    for pieza in fila:
      if pieza != "  ":
        if pieza[0] == "B":
          conteodeBlancas["TT"] += 1
          conteodeBlancas[pieza[1]] += 1
        else:
          conteodeNegras["TT"] += 1
          conteodeNegras[pieza[1]] += 1

  # Verifica que no hayan más de 16 piezas por jugador, hayan reyes, no hayan más de 2 torres, no más de una dama, no más de 2 caballos ni alfiles, no más de 8 peones. De ser así se considera el tablero como válido y se retorna True; en el caso contrario se retorna False
  if conteodeBlancas["TT"] <= 16 and conteodeNegras["TT"] <= 16 and conteodeBlancas["R"] == 1 and conteodeNegras["R"] == 1 and conteodeNegras["T"] <= 2 and conteodeNegras["D"] <= 1 and conteodeNegras["C"] <= 2 and conteodeNegras["A"] <= 2 and conteodeNegras["P"] <= 8 and conteodeBlancas["T"] <= 2 and conteodeBlancas["D"] <= 1 and conteodeBlancas["C"] <= 2 and conteodeBlancas["A"] <= 2 and conteodeBlancas["P"] <= 8:
    return True
  else:
    return False

# FUNCIÓN (4)  
def hay_jaque(tablero):
  # Entrada: tablero con una jugada válida según los parámetros de la función "es_valido(tablero)"
  # Proceso: Determina el estado de jaque de los reyes
  # Salida: devuelve -1 si ningún rey está amenazado, 0 si el rey blanco está amenazado, 1 si el rey negro está amenazado y 2 si ambos reyes están amenazados

  # Se buscan los reyes y se guardan sus coordenadas como una tupla en las variables posNR para el rey negro y posBR para el rey blanco
  for i in range(8):
    for j in range(8):
      if tablero[i][j] == "NR":
        posNR = (i,j)
      elif tablero[i][j] == "BR":
        posBR = (i,j)

  # Diccionario que almacena todos los posibles movimientos en una sola jugada por cada pieza presente (excepto peones) como tuplas, para luego poder verificar el jaque
  movimientos = {"T":[(-7,0),(-6,0),(-5,0),(-4,0),(-3,0),(-2,0),(-1,0),(1,0),(2,0),(3,0),(4,0),(5,0),(6,0),(7,0),(0,-7),(0,-6),(0,-5),(0,-4),(0,-3),(0,-2),(0,-1),(0,1),(0,2),(0,3),(0,4),(0,5),(0,6),(0,7)],"A":[(-7,-7),(-6,-6),(-5,-5),(-4,-4),(-3,-3),(-2,-2),(-1,-1),(-7,7),(-6,6),(-5,5),(-4,4),(-3,3),(-2,2),(-1,1),(1,-1),(2,-2),(3,-3),(4,-4),(5,-5),(6,-6),(7,-7),(1,1),(2,2),(3,3),(4,4),(5,5),(6,6),(7,7)],"C":[(-2,-1),(-2,1),(-1,-2),(-1,2),(2,-1),(2,1),(1,-2),(1,2)],"D":[(-7,0),(-6,0),(-5,0),(-4,0),(-3,0),(-2,0),(-1,0),(1,0),(2,0),(3,0),(4,0),(5,0),(6,0),(7,0),(0,-7),(0,-6),(0,-5),(0,-4),(0,-3),(0,-2),(0,-1),(0,1),(0,2),(0,3),(0,4),(0,5),(0,6),(0,7),(-7,-7),(-6,-6),(-5,-5),(-4,-4),(-3,-3),(-2,-2),(-1,-1),(-7,7),(-6,6),(-5,5),(-4,4),(-3,3),(-2,2),(-1,1),(1,-1),(2,-2),(3,-3),(4,-4),(5,-5),(6,-6),(7,-7),(1,1),(2,2),(3,3),(4,4),(5,5),(6,6),(7,7)]}

  # Diccionario que almacena todos los posibles movimientos en una sola jugada por cada peon según su color como tuplas, para luego poder verificar el jaque con peones
  peon = {"B":[(1,-1),(1,1)],"N":[(-1,-1),(-1,1)]}

  def peones(pos, color):
    # Entrada: posición del rey a verificar y el color de las piezas que lo podrían atacar (color contrario)
    # Proceso: se toman las tuplas del diccionario de peones definido previamente, dependiendo del color ingresado y se analizan, movimeinto por movimiento si es que esta pondría en jaque al rey.
    # Salida: De ponerse el rey en jaque se devuelve True; de lo contrario se devuelve False

    # Se toma cada uno de los posibles movimientos del peon dependiendo del color del rey y se le suma a la posición del rey en x y en y para verificar si la supuesta pieza efectivamente está en esa posición, de ser así se retorna True; caso contrario retorna False
    if color == "N":
      for mov in peon["N"]:
        nx = pos[0] + mov[0]
        ny = pos[1] + mov[1]
        if 0 <= nx < 8 and 0 <= ny < 8:
          if tablero[nx][ny] == f"{color}P":
            return True
      return False
    elif color == "B":
      for mov in peon["B"]:
        nx = pos[0] + mov[0]
        ny = pos[1] + mov[1]
        if 0 <= nx < 8 and 0 <= ny < 8:
          if tablero[nx][ny] == f"{color}P":
            return True
      return False
  
  def ataque(pos, color):
    # Entrada: posición del rey a verificar y el color de las piezas que lo podrían atacar (color contrario)
    # Proceso: se toman las tuplas del diccionario definido previamente y se analizan, pieza  por pieza y movimeinto por movimiento si es que esta pondría en jaque al rey.
    # Salida: De ponerse el rey en jaque se devuelve True; de lo contrario se devuelve False

    # Se toma cada uno de los posibles movimientos por piezas (exceptuando el peon) y se le suma a la posición del rey en x y en y para verificar si la supuesta pieza efectivamente está en esa posición, de ser así, se ve si hay piezas entremedio y de no ser así se retorna True; caso contrario continua el loop y si ninguna pieza cumple, retorna False
    for pieza, mov in movimientos.items():
      for movi in mov:
        nx = pos[0] + movi[0]
        ny = pos[1] + movi[1]
        if 0 <= nx < 8 and 0 <= ny < 8:
          # En el caso de que la casilla hipotética calculada arriba sea igual a la casilla real (existe esa pieza que ataca al rey en dicha posición), se usa nx2 y ny2 para poder saber el espacio entre la posición del rey y la pieza, para luego verificar si hay otras piezas entre la atacante y el rey, mientras la pieza atacante no sea un caballo, en ese caso se retorna directamente True
          if tablero[nx][ny] == f"{color}{pieza}":
            if pieza != "C":
              if movi[0] != 0:
                nx2 = movi[0] // abs(movi[0])
              else:
                nx2 = 0
              if movi[1] != 0:
                ny2 = movi[1] // abs(movi[1])
              else:
                ny2 = 0
              # Espacio entre pieza atacante y rey (coordenadas x e y) 
              espaciox = pos[0] + nx2
              espacioy = pos[1] + ny2
          # Se buscan espacios usados por otras piezas dentro del espacio que debería estar vacío. Si se encuentran piezas bloqueando se repite el bloque for de arriba; en el caso contrario, de completar el while sin pasar por el break, se retorna True
              while (espaciox,espacioy) != (nx,ny):
                if tablero[espaciox][espacioy] != "  ":
                  break
                espaciox += nx2
                espacioy += ny2
              else:
                return True
            elif pieza == "C":
              return True # Tener cuidado con la indentación de este return
    return False

  # Esto asigna true o false a las comprobaciones de check en la comprobación de todas las piezas y luego, si no hay check, en la comprobación de peones
  if not ataque(posBR,"N"):
    checkBR = peones(posBR,"N")
  else:
    checkBR = True
  if not ataque(posNR,"B"):
    checkNR = peones(posNR,"B")
  else:
    checkNR = True

  # Estos son los retornos finales, que verifican según el valor obtenido previamente y asignado a checkBR y checkNR si ningún rey está amenazado (-1), si el rey blanco está amenazado (0), si el rey negro está amenazado (1) o si ambos lo están (2); se retornan los valores que están en este comentario dentro de los paréntesis en cada caso
  if not checkBR and not checkNR:
    return -1
  elif checkBR and not checkNR:
    return 0
  elif not checkBR and checkNR:
    return 1
  else:
    return 2

#FIN DEL PROGRAMA