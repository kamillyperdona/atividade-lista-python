# --- CÓDIGO INICIAL ---
notas = [7.5, 8.0, 6.0, 9.5, 5.5, 8.5, 7.0, 9.0, 6.5, 8.0]
nomes = ['Carlos', 'Ana', 'Bruno', 'Ana', 'Diego', 'Ana', 'Bruno']

# --- RESOLUÇÃO DOS PASSOS ---

# 1. Calcule a média das notas usando sum() e len() com 2 casas decimais
media = sum(notas) / len(notas)
print(f"1. Média das notas: {media:.2f}")

# 2. Maior e menor nota, e quantos alunos estão acima da média
maior_nota = max(notas)
menor_nota = min(notas)
acima_da_media = sum(1 for nota in notas if nota > media)

print(f"2. Maior nota: {maior_nota} | Menor nota: {menor_nota}")
print(f"   Alunos acima da média: {acima_da_media}")

# 3. Conte quantas vezes 'Ana' aparece na lista nomes
total_ana = nomes.count('Ana')
print(f"3. O nome 'Ana' aparece: {total_ana} vezes")

# 4. Encontre o índice da primeira ocorrência de 'Bruno'
indice_bruno = nomes.index('Bruno')
print(f"4. Índice da primeira ocorrência de 'Bruno': {indice_bruno}")

# 5. Crie uma lista com nomes sem repetição (sem set), mantendo a ordem original
nomes_unicos = []
for nome in nomes:
    if nome not in nomes_unicos:
        nomes_unicos.append(nome)
print(f"5. Nomes sem repetição: {nomes_unicos}")
