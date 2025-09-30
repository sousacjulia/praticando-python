#1 Crie uma função chamada encontrar_palavras que aceite dois parâmetros: lista_de_palavras e letra.
def encontrar_palavras(lista_de_palavras, letra):
  # crie uma lista vazia para armazenar as palavras que você encontrar.
  palavras_encontradas = []
  letra = letra.lower()
  # Use um loop for para percorrer a lista_de_palavras.
  for palavra in lista_de_palavras:
    # Dentro do loop, use a lógica de if para verificar se a letra está em cada palavra.
    if letra in palavra.lower():
      palavras_encontradas.append(palavra)
      
  return palavras_encontradas

  
animais = ["gato", "cachorro", "elefante", "pato", "girafa"]

print(encontrar_palavras(animais,"g"))
print(encontrar_palavras(animais, "A")) 




