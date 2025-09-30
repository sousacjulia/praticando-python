def  encontrar_indices (lista, item_procurado):
  indices_encontrados = []
  
  for i in range(len(lista)):
     if lista[i] == item_procurado:
       indices_encontrados.append(i)
    
  return indices_encontrados

# %%
def remover_todos(lista, item_a_remover):
  lista_limpa = []
  for item  in lista:
    if item != item_a_remover:
      lista_limpa.append(item)
      
  return lista_limpa
  

numeros = [1, 5, 3, 5, 8, 5]
item_para_remover = 5

lista_sem_cincos = remover_todos(numeros, item_para_remover)
print(lista_sem_cincos)
# Saída esperada: [1, 3, 8]


"""
item_para_remover = 5

lista_sem_cincos = remover_todos(numeros, item_para_remover)
print(lista_sem_cincos)
      
indices_encontrados = encontrar_indices(numeros, item)
print(indices_encontrados)
# Saída esperada: [1, 3, 5]



"""

# %%
