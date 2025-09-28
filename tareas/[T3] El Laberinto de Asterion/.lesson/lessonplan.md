# Soluciones
  
## Solución Viru

```python
def cargar_laberinto(name):
  data = name.split(".")
  if len(data) == 2:
      if data[1]=="lab":
          with open(name,"r") as a:
              lista = a.readlines()
          mapa = []
          for e in lista:
              fila = e.strip().split(" ")
              mapa.append(fila)
          return mapa
  return []



def encontrar(mapa,char):
  i=0
  while i < len(mapa):
      j=0
      while j < len(mapa[i]):
        if char == mapa[i][j].strip():
            return [i,j]
        j+=1    
      i+=1




def recuperar_camino(mapa):
  pos = encontrar(mapa,"EE")
  posX = pos[0]
  posY = pos[1]
  lista_movimientos = ["Entrada"]
  while mapa[posX][posY] != "SS":
      #print(posX,posY)

      if mapa[posX][posY] == "PP":
          #print("PORTAL")
          mapa[posX][posY] = "XX"
          pos = encontrar(mapa,"PP")            
          posX = pos[0]
          posY = pos[1]
          mapa[posX][posY] = "XX"
          lista_movimientos.append("Portal")
      else:
          mapa[posX][posY] = "XX"
          se_movio = False

          if posX > 0  and not se_movio:
              #print("AR")
              if mapa[posX-1][posY] in ["**","SS","PP"]:
                  posX = posX-1
                  posY = posY
                  se_movio = True
                  lista_movimientos.append("AR")

          if posY > 0 and not se_movio:
              #print("IZ")
              if mapa[posX][posY-1] in ["**","SS","PP"]:
                  posX = posX
                  posY = posY-1
                  se_movio = True
                  lista_movimientos.append("IZ")

          if posX < len(mapa)-1 and not se_movio:
              #print("AB")
              if mapa[posX+1][posY] in ["**","SS","PP"]:
                  posX = posX+1
                  posY = posY
                  se_movio = True
                  lista_movimientos.append("AB")

          if posY < len(mapa[0])-1 and not se_movio:
              #print("DE")
              if mapa[posX][posY+1] in ["**","SS","PP"]:        
                  posX = posX
                  posY = posY+1
                  se_movio = True
                  lista_movimientos.append("DE")


  lista_movimientos.append("Salida")
  return lista_movimientos


print(recuperar_camino(cargar_laberinto("mapa_7.lab")))
```


## Solución Javier
Con esta hice los test cases :'v

```python
"""Solución Tarea 3
"""
WALL = "##"
SPACE = ".."
START = "EE"
EXIT = "SS"
PATH = "**"
PORTAL = "PP"


def readfile(filename: str) -> str:
    """Lee un archivo como string"""
    with open(filename, "r", encoding="utf8") as f:
        contents = f.read()
    return contents


def parse_labyrinth(lab_file_name: str) -> list:
    """Lee un laberinto como lista de listas"""
    if not lab_file_name.endswith('.lab'):
        return  []
    lab_source = readfile(lab_file_name)

    lab_lines = lab_source.split('\n')
    labyrinth = []
    for line in lab_lines:
        labyrinth.append(line.split(" "))

    return labyrinth


def find_point(labyrinth: list, point: str) -> list[int, int]:
    """Retorna la primera posición en que se encontró un punto con el valor dado"""
    for row, line in enumerate(labyrinth):
        for col, cell in enumerate(line):
            if cell == point:
                return [row, col]
    return []


def get_start(labyrinth: list) -> list[int, int]:
    """Retorna la posición inicial del laberinto."""
    return find_point(labyrinth, START)


def get_exit(labyrinth: list) -> list[int, int]:
    """Retorna la salida del laberinto."""
    return find_point(labyrinth, EXIT)


def is_portal(labyrinth: list, pos: list[int, int]) -> bool:
    """Retorna si la celda es portal"""
    return labyrinth[pos[0]][pos[1]] == (PORTAL)


def is_path(labyrinth: list, pos: list[int, int]) -> bool:
    """Retorna si es parte del camino o no."""
    return (labyrinth[pos[0]][pos[1]] == PATH
            or is_portal(labyrinth, pos)
            or labyrinth[pos[0]][pos[1]] == EXIT)


def get_next_portal(labyrinth: list, pos: list[int, int]) -> list[int, int]:
    """Obtiene la posición del portal hermano del entregado"""
    portal_row = pos[0]
    portal_col = pos[1]
    portal = labyrinth[portal_row][portal_col]

    for row, line in enumerate(labyrinth):
        for col, cell in enumerate(line):
            if not (row == portal_row and col == portal_col) and cell == portal:
                return [row, col]

    return []


def is_valid_move(labyrinth: list, new_pos: list[int, int]) -> bool:
    """Define si puede moverse dentro del laberinto o no."""
    return 0 <= new_pos[0] < len(labyrinth) and 0 <= new_pos[1] < len(labyrinth[0])


def retrive_path(labyrinth: list) -> list[str]:
    """Señala los movimientos del camino marcado en el laberinto."""
    start = get_start(labyrinth)
    end = get_exit(labyrinth)

    up = (-1, 0)
    down = (1, 0)
    left = (0, -1)
    right = (0, 1)

    moves = [up, down, left, right]
    move_names = ["AR", "AB", "IZ", "DE"]

    movements = ["Entrada"]
    current_pos = start
    last_pos = start
    while current_pos != end:
        found_path = False
        i = 0
        while not found_path and i < len(moves):
            new_pos = [current_pos[0] + moves[i][0], current_pos[1] + moves[i][1]]
            if (new_pos != last_pos
                    and is_valid_move(labyrinth, new_pos)
                    and is_path(labyrinth, new_pos)):
                movements.append(move_names[i])
                found_path = True
            i += 1
        if not found_path:
            return movements
        if is_portal(labyrinth, new_pos):
            movements.append("Portal")
            new_pos = get_next_portal(labyrinth, new_pos)
        last_pos = current_pos
        current_pos = new_pos

    movements.append("Salida")

    return movements


encontrar_entrada = get_start
encontrar_salida = get_exit
cargar_laberinto = parse_labyrinth
recuperar_camino = retrive_path
```