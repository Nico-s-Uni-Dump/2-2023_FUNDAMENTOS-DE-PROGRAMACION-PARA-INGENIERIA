# Input
ingreso = input("Ingrese un número entero positivo: ")
print(ingreso)
ingreso = list(ingreso)
salida = ""
# Process
i = 1
while i < len(ingreso):
  if int(ingreso[i-1])+int(ingreso[i]) == 10:
    ingreso.pop(i)
    ingreso.pop(i-1)
    salida = "".join(ingreso)
    print(salida)  # Output
    i = 0
  i += 1