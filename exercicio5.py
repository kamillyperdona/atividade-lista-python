# --- CÓDIGO INICIAL ---
turma = [
    ['Alice', 8.0, 7.5, 9.0],
    ['Bruno', 6.5, 7.0, 8.0],
    ['Carla', 9.5, 9.0, 9.5],
    ['Diego', 5.0, 6.0, 5.5],
    ['Elena', 7.0, 8.5, 7.5],
]

# --- RESOLUÇÃO DOS PASSOS ---

# 1. Imprima o nome e a média de cada aluno (calculando a média das 3 notas)
print("1. Média individual de cada aluno:")
medias_individuais = {}
for aluno in turma:
    nome = aluno[0]
    # As notas estão nos índices 1, 2 e 3 de cada sublista
    media_aluno = sum(aluno[1:4]) / 3
    medias_individuais[nome] = media_aluno
    print(f"   {nome}: {media_aluno:.2f}")

# 2. Encontre e imprima o nome do aluno com maior média
aluno_maior_media = max(medias_individuais, key=medias_individuais.get)
print(f"\n2. Aluno com maior média: {aluno_maior_media} ({medias_individuais[aluno_maior_media]:.2f})")

# 3. Imprima a lista de alunos aprovados (média >= 6.0) e reprovados
aprovados = [nome for nome, media in medias_individuais.items() if media >= 6.0]
reprovados = [nome for nome, media in medias_individuais.items() if media < 6.0]
print(f"\n3. Aprovados: {aprovados}")
print(f"   Reprovados: {reprovados}")

# 4. Calcule a média geral da turma
media_geral = sum(medias_individuais.values()) / len(medias_individuais)
print(f"\n4. Média geral da turma: {media_geral:.2f}")

# 5. Adicione o novo aluno 'Felipe' e exiba o ranking decrescente
turma.append(['Felipe', 8.0, 7.5, 8.5])

# Criamos uma lista de tuplas (nome, média) com todos, incluindo o Felipe
ranking = []
for aluno in turma:
    nome = aluno[0]
    media_aluno = sum(aluno[1:4]) / 3
    ranking.append((nome, media_aluno))

# Ordena a lista de tuplas com base no segundo elemento (índice 1, que é a média)
ranking_ordenado = sorted(ranking, key=lambda x: x[1], reverse=True)

print("\n5. Ranking da turma (Ordem Decrescente de Média):")
for posicao, (nome, media) in enumerate(ranking_ordenado, start=1):
    print(f"   {posicao}º lugar: {nome} - Média: {media:.2f}")
