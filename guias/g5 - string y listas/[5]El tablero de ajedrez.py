# Input
ingreso = input().split(",")
# Process
tablero = [["  ", "  ", "  ", "  ", "  ", "  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ", "  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ", "  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ", "  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ", "  ", "  ", "  "],["  ", "  ", "  ", "  ", "  ", "  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ", "  ", "  ", "  "], ["  ", "  ", "  ", "  ", "  ", "  ", "  ", "  "]]
for pieza in ingreso:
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
  pieza = pieza[:-2]
  tablero[posx][posy] = pieza
# Output
print(tablero)