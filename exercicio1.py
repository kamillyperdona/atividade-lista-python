# --- CÓDIGO INICIAL ---
frutas = ['maçã', 'banana', 'laranja', 'uva', 'melancia']
numeros = [10, 25, 3, 47, 8, 15, 30]

# --- RESOLUÇÃO DOS PASSOS ---

# 5. Imprima o primeiro e o último elemento (sem e com índice negativo)
print("5. Sem índice negativo - Primeiro:", frutas[0], "| Último:", frutas[len(frutas) - 1])
print("5. Com índice negativo - Primeiro:", frutas[-5], "| Último:", frutas[-1])

# 6. Adicione 'morango' ao final e insira 'kiwi' na posição 2
frutas.append('morango')
frutas.insert(2, 'kiwi')

# 7. Remova 'banana' da lista frutas
frutas.remove('banana')

# 8. Percorra a lista numeros com um for e imprima apenas os maiores que 15
print("\n8. Números maiores que 15:")
for numero in numeros:
    if numero > 15:
        print(numero)

# 9. Imprima a lista numeros em ordem crescente e decrescente (sem modificar a original)
print("\n9. Ordem crescente:", sorted(numeros))
print("9. Ordem decrescente:", sorted(numeros, reverse=True))
