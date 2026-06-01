# --- CÓDIGO INICIAL ---
palavras = ['python', 'lista', 'programação', 'código', 'loop', 'função']
numeros = list(range(1, 21)) # 1 até 20

# --- RESOLUÇÃO DOS PASSOS ---

# 1. Quadrados de 1 a 10
# range(1, 11) gera os números de 1 a 10
quadrados = [x**2 for x in range(1, 11)]
print("1. Quadrados de 1 a 10:", quadrados)

# 2. Apenas os números pares da lista 'numeros'
pares = [num for num in numeros if num % 2 == 0]
print("2. Números pares:", pares)

# 3. Comprimento (len) de cada palavra
tamanhos = [len(palavra) for palavra in palavras]
print("3. Comprimento das palavras:", tamanhos)

# 4. Palavras com mais de 5 letras, em maiúsculas (.upper())
longas_maiusculas = [palavra.upper() for palavra in palavras if len(palavra) > 5]
print("4. Mais de 5 letras em maiúsculas:", longas_maiusculas)

# 5. Lista de tuplas (número, quadrado) de 1 a 5
tuplas_quadrados = [(x, x**2) for x in range(1, 6)]
print("5. Tuplas (n, n²):", tuplas_quadrados)
