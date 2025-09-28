# Función para contar vocales
def contar_vocales(text):
    # Entrada: texto como string
    # Proceso: se separa cada caracter del texto como una lista, luego se recorre cada uno de ellos y se verifica si es una vocal. De ser así, se suma 1 al contador de vocales; caso contrario continúa con el siguiente caracter hasta finalizar
    # Salida: devuelve el contador de vocales
    
    caracteres = list(text)
    CONTADOR = 0
    for letra in caracteres:
        if letra.lower() in "aeiouáéíóúü":
            CONTADOR += 1
    return CONTADOR
