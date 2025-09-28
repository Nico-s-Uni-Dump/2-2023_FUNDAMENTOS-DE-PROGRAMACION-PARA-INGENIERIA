#CÓDIGO NO FUNCIONA
#############################

def cypher_text(text,key):
  if len(key) !=2:
    return -1
  palabra1 = key[0]
  palabra2 = key[1]
  if len(palabra1) != len(palabra2):
    return -1
  if len(palabra1) != len(set(palabra1)):
    return -1
  if len(palabra2) != len(set(palabra2)):
    return -1

  for _ in range(len(text)):
    for _ in range(len(text)):
      for m in range(len(palabra1)):
        text = text.replace(palabra1[m],palabra2[m]).replace(palabra2[m],palabra1[m])
  return text