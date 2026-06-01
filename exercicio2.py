# --- CÓDIGO INICIAL ---
letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']

# --- RESOLUÇÃO DOS PASSOS ---

# 1. Extraia os 4 primeiros elementos da lista (índices 0 a 3)
print("1. Quatro primeiros:", letras[:4])

# 2. Extraia do 3º ao 7º elemento (inclusive)
# O 3º elemento é o índice 2 ('c') e o 7º é o índice 6 ('g'). Usamos fim=7 para incluir o 6.
print("2. Do 3º ao 7º elemento:", letras[2:7])

# 3. Extraia os 3 últimos elementos usando slicing
print("3. Três últimos:", letras[-3:])

# 4. Crie uma cópia invertida da lista completa usando slicing
print("4. Lista invertida:", letras[::-1])

# 5. Extraia apenas os elementos de índice par usando o passo no slicing
print("5. Índices pares:", letras[::2])
