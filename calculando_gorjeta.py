
#perguntar valor da conta:
valor_da_conta_str = input("Qual o valor da conta? ")

#converter o valor da conta para float:
valor_da_conta = float(valor_da_conta_str.replace(',','.'))

#perguntar a porcentagem da gorjeta:
porcentagem_gorjeta_str = input("Qual o porcentagem de gorjeta desejada? (exemplo: 15)")

#converter o texto para um numero int. Recebemos a entrada do usuario em str, agora precisamos converter para int
porcentagem_gorjeta = int(porcentagem_gorjeta_str)

#calcular o valor da gorjeta
valor_da_gorteja = valor_da_conta * (porcentagem_gorjeta / 100)

#valor total
total_final = valor_da_conta + valor_da_gorteja

#saidas
print(f"O valor da gorteja é: R${valor_da_gorteja:.2f}")

print(f"O a conta final a ser paga é: R${total_final:.2f}")