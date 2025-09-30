
def verificar_aluguel(idade, carteira):
  if idade >= 21 and carteira:
    return "Você pode alugar um carro"

  elif idade < 21:
    return"Desculpe, você não possui idade o suficiente."
  else: 
    return "Desculpe, você não tem uma carteira de motorista válida."
    
    
idade_julia = 27
tem_carteira = False

idade_aristides = 29
tem_carteira_ari = True    

print(verificar_aluguel(idade_julia, tem_carteira))
print(verificar_aluguel(idade_aristides, tem_carteira_ari))