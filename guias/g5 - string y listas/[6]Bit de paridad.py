# INPUT
flujo = input("Ingrese la serie de mensajes: ").split(" ")
total = len(flujo)
# PROCESS
# Checksum
def checksum(bits):
  suma = bits[:-1]
  suma = "+".join(suma)
  suma = eval(suma)
  if suma % 2 == 0:
    if bits[-1] == "0":
      return 1
    else:
      return 0
  else:
    if bits[-1] == "1":
      return 1
    else:
      return 0
i = 0
for check in flujo:
  i += checksum(check)
# OUTPUT
if i > (total/2):
  print(f">50% mensajes correctos: {i} de {total}")
elif i == (total/2):
  print(f"50% mensajes correctos: {i} de {total}")
else:
  print(f"<50% mensajes correctos: {i} de {total}")