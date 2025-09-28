# Input
usuarios = input("Ingrese los datos: ").split("|")
equipos = {}
# Process
for info in usuarios:
  datos = info.split(",")
  nombre = datos[0]
  equipo = datos[1]
  puntos = int(datos[2])
  if equipo in equipos:
    if puntos > equipos[equipo][1]:
      equipos[equipo] = (nombre, puntos)
  else:
    equipos[equipo] = (nombre, puntos)
# Output
for equipo, mejor in equipos.items():
  print(f"{equipo}: {mejor[0]} con {mejor[1]} pts")