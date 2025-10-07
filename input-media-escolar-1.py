#passo 1: definir notas
nota_prova_1_str = input("Insira nota da primeira prova:")
nota_prova_1 = float(nota_prova_1_str.replace(',', '.'))

nota_prova_2_str = input("Insira nota da segunda prova:")
nota_prova_2 = float(nota_prova_2_str.replace(',', '.'))

nota_trabalho_str = input("Insira nota do trabalho:")
nota_trabalho = float(nota_trabalho_str.replace(',', '.'))


#passo 2: definir os pesos(variaveis e aritmetica)
PESO_PROVA = 2  # provas 1 e 2 terão peso 2
PESO_TRABALHO = 3  # trabalho final terá peso 3
ponderada_1 = nota_prova_1 * PESO_PROVA
ponderada_2 = nota_prova_2 * PESO_PROVA
ponderada_trabalho = nota_trabalho * PESO_TRABALHO

# passo 3: calcular o somatorio total
somas_notas = ponderada_1 + ponderada_2 + ponderada_trabalho

somas_pesos = PESO_PROVA + PESO_PROVA + PESO_TRABALHO

#passo 4: média final
media_final = somas_notas / somas_pesos

#passo 5: avaliar a situação do aluno
#usando lógica booleana
nota_minima_aprovacao = 7.0
aprovado = media_final >= nota_minima_aprovacao

if aprovado:
  status_aluno = "Sim, aluno foi aprovado!"
else:
  status_aluno = "Não, aluno foi reprovado!"

print(f"Média final calculada: {media_final:.2f}")
print(f"Nota mínima para aprovação: {nota_minima_aprovacao}")
print(f"Aluno aprovado? {status_aluno}")