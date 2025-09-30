#Pedir o preço do produto:
preco_original_str = input("Qual o preço original do produto? ")
preco_original = float(preco_original_str.replace(',','.'))

#Pedir a taxa de imposto:
aliquota_imposto_str = input("Qual a aliquota de imposta em porcentagem? (exemplo: 15)")
aliquota_imposto = float (aliquota_imposto_str.replace(',','.'))

#Calcular o valor do imposto:
valor_imposto = preco_original * (aliquota_imposto / 100)
#Calcular o preço final:
valor_final_com_imposto = preco_original + valor_imposto

#Saídas:
print(f"Valor do imposto: R${valor_imposto:.2f}")

print(f"Preço final: R${valor_final_com_imposto:.2f}")

