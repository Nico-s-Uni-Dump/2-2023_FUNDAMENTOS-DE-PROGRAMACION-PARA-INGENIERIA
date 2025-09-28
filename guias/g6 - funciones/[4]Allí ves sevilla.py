def is_palindrome(text):
  # Entrada: texto como string.
  # Proceso: se eliminan los caracteres de puntuación del string, se cambian las letras con tílde a sin tílde y se pone todo en mínuscula para verificar si el texto es palíndromo o no.
  # Salida: True si el texto es palíndromo, False si no lo es.
  
  # Caracteres a eliminar
  eliminar = [" ",",",".",";",":","'",'"',"“","”","?","¿","!","¡"]
  # Bucle que elimina los caracteres de la lista del string
  for caracter in eliminar:
    text = text.replace(caracter,"")
  text = text.lower() # Minúscula
  # Cambio de tildes a sin tildes
  text = text.replace("á","a")
  text = text.replace("é","e")
  text = text.replace("í","i")
  text = text.replace("ó","o")
  text = text.replace("ú","u")
  return text == text[::-1] # Verificación
