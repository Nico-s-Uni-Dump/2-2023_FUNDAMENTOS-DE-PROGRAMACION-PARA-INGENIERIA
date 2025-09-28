def limpiar_palabras(texto):
  # Entrada: string de texto.
  # Proceso: se sacan todos los caracteres de puntuación del string y luego se separan sus palabras en una lista
  # Salida: se retorna la lista de palabras sin caracteres de puntuación
  
  eliminar = [",",".",";","!","¡","?","¿","'",'"'] # Caracteres a eliminar
  # Bucle que busca los caracteres de puntuación y los elimina
  for caracter in eliminar:
    texto = texto.replace(caracter,'')
  separar = texto.split(" ") # Separa el texto en la lista de palabras
  return separar