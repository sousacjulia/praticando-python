estoque_inicial = {
    "camisa": 10,
    "calça": 5,
    "sapato": 2,
    "meia": 20
}

vendas_do_dia = ["camisa", "calça", "camisa", "sapato", "sapato", "sapato"]


def processar_venda(inventario, itens_vendidos):
  for item in itens_vendidos:
    if item in inventario and inventario[item] > 0:
      inventario [item] -= 1
      
  return inventario
    
print(processar_venda(estoque_inicial, vendas_do_dia))