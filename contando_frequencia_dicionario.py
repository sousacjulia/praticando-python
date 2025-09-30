def contar_frequencia(lista_de_itens):
  contagem = {}

  for item in lista_de_itens:
    if item in contagem:
      contagem[item] += 1
    else:
      contagem[item] = 1

  return contagem

