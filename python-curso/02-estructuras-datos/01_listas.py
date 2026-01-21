"""
ESTRUCTURAS DE DATOS - LISTAS
==============================

Las listas son colecciones ordenadas y mutables que pueden contener elementos de cualquier tipo.
"""

# ========================================
# CREACIÓN DE LISTAS
# ========================================

print("=== CREACIÓN DE LISTAS ===")

# Lista vacía
lista_vacia = []
otra_lista_vacia = list()

# Lista con elementos
numeros = [1, 2, 3, 4, 5]
frutas = ["manzana", "banana", "naranja"]
mixta = [1, "texto", 3.14, True, [1, 2]]  # Puede tener diferentes tipos

print(f"Números: {numeros}")
print(f"Frutas: {frutas}")
print(f"Mixta: {mixta}")

# ========================================
# ACCESO A ELEMENTOS
# ========================================

print("\n=== ACCESO A ELEMENTOS ===")

colores = ["rojo", "verde", "azul", "amarillo", "morado"]

# Índices positivos (desde el inicio)
print(f"Primer color: {colores[0]}")
print(f"Tercer color: {colores[2]}")

# Índices negativos (desde el final)
print(f"Último color: {colores[-1]}")
print(f"Penúltimo color: {colores[-2]}")

# ========================================
# SLICING (REBANADO)
# ========================================

print("\n=== SLICING ===")

numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(f"Lista completa: {numeros}")
print(f"Primeros 5: {numeros[:5]}")
print(f"Últimos 5: {numeros[-5:]}")
print(f"Del índice 2 al 7: {numeros[2:8]}")
print(f"Elementos pares (paso 2): {numeros[::2]}")
print(f"Elementos impares: {numeros[1::2]}")
print(f"Lista invertida: {numeros[::-1]}")

# ========================================
# MODIFICACIÓN DE LISTAS
# ========================================

print("\n=== MODIFICACIÓN ===")

# Cambiar un elemento
frutas = ["manzana", "banana", "naranja"]
print(f"Original: {frutas}")
frutas[1] = "pera"
print(f"Después de cambiar índice 1: {frutas}")

# Cambiar múltiples elementos
numeros = [1, 2, 3, 4, 5]
numeros[1:4] = [20, 30, 40]
print(f"Números modificados: {numeros}")

# ========================================
# AGREGAR ELEMENTOS
# ========================================

print("\n=== AGREGAR ELEMENTOS ===")

animales = ["perro", "gato"]
print(f"Original: {animales}")

# append() - agregar al final
animales.append("pájaro")
print(f"Después de append: {animales}")

# insert() - insertar en posición específica
animales.insert(1, "hamster")
print(f"Después de insert en índice 1: {animales}")

# extend() - agregar múltiples elementos
animales.extend(["pez", "tortuga"])
print(f"Después de extend: {animales}")

# Concatenación con +
mas_animales = animales + ["conejo", "serpiente"]
print(f"Concatenación: {mas_animales}")

# ========================================
# ELIMINAR ELEMENTOS
# ========================================

print("\n=== ELIMINAR ELEMENTOS ===")

numeros = [10, 20, 30, 40, 50, 30]
print(f"Original: {numeros}")

# remove() - elimina la primera ocurrencia del valor
numeros.remove(30)
print(f"Después de remove(30): {numeros}")

# pop() - elimina y retorna elemento por índice (último por defecto)
ultimo = numeros.pop()
print(f"pop() retornó: {ultimo}, lista: {numeros}")

segundo = numeros.pop(1)
print(f"pop(1) retornó: {segundo}, lista: {numeros}")

# del - elimina por índice o slice
del numeros[0]
print(f"Después de del numeros[0]: {numeros}")

# clear() - vacía la lista
numeros_temp = [1, 2, 3]
numeros_temp.clear()
print(f"Después de clear(): {numeros_temp}")

# ========================================
# MÉTODOS ÚTILES
# ========================================

print("\n=== MÉTODOS ÚTILES ===")

numeros = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"Lista: {numeros}")

# len() - longitud
print(f"Longitud: {len(numeros)}")

# count() - contar ocurrencias
print(f"Cantidad de 1s: {numeros.count(1)}")

# index() - encontrar índice de un valor
print(f"Índice del primer 4: {numeros.index(4)}")

# sort() - ordenar in-place
numeros.sort()
print(f"Ordenada ascendente: {numeros}")

numeros.sort(reverse=True)
print(f"Ordenada descendente: {numeros}")

# sorted() - retorna nueva lista ordenada
original = [5, 2, 8, 1]
ordenada = sorted(original)
print(f"Original: {original}, Ordenada: {ordenada}")

# reverse() - invertir in-place
numeros = [1, 2, 3, 4, 5]
numeros.reverse()
print(f"Invertida: {numeros}")

# min(), max(), sum()
numeros = [10, 5, 20, 15, 8]
print(f"Mínimo: {min(numeros)}, Máximo: {max(numeros)}, Suma: {sum(numeros)}")

# ========================================
# COMPRENSIONES DE LISTAS
# ========================================

print("\n=== COMPRENSIONES DE LISTAS ===")

# Crear lista de cuadrados
cuadrados = [x**2 for x in range(1, 6)]
print(f"Cuadrados del 1 al 5: {cuadrados}")

# Con condición
pares = [x for x in range(1, 11) if x % 2 == 0]
print(f"Números pares del 1 al 10: {pares}")

# Transformar strings
palabras = ["hola", "mundo", "python"]
mayusculas = [palabra.upper() for palabra in palabras]
print(f"En mayúsculas: {mayusculas}")

# Comprensión con if-else
numeros = [1, 2, 3, 4, 5]
etiquetas = ["par" if x % 2 == 0 else "impar" for x in numeros]
print(f"Etiquetas: {etiquetas}")

# ========================================
# COPIAR LISTAS
# ========================================

print("\n=== COPIAR LISTAS ===")

# Referencia (¡NO es una copia!)
lista1 = [1, 2, 3]
lista2 = lista1  # Ambas apuntan al mismo objeto
lista2.append(4)
print(f"lista1: {lista1}, lista2: {lista2}")  # Ambas cambian

# Copia superficial (shallow copy)
lista3 = [1, 2, 3]
lista4 = lista3.copy()  # o lista3[:]
lista4.append(4)
print(f"lista3: {lista3}, lista4: {lista4}")  # Solo lista4 cambia

# ========================================
# LISTAS ANIDADAS (MATRICES)
# ========================================

print("\n=== LISTAS ANIDADAS ===")

# Matriz 3x3
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matriz:")
for fila in matriz:
    print(fila)

print(f"\nElemento [1][2]: {matriz[1][2]}")  # 6

# ========================================
# EJERCICIOS PRÁCTICOS
# ========================================

print("\n=== EJERCICIOS ===")

# 1. Encontrar el segundo número más grande
numeros = [45, 12, 78, 34, 89, 23, 67]
ordenados = sorted(numeros, reverse=True)
print(f"\n1. Lista: {numeros}")
print(f"   Segundo más grande: {ordenados[1]}")

# 2. Eliminar duplicados
numeros = [1, 2, 2, 3, 4, 4, 5, 1]
sin_duplicados = list(set(numeros))
sin_duplicados.sort()
print(f"\n2. Con duplicados: {numeros}")
print(f"   Sin duplicados: {sin_duplicados}")

# 3. Combinar dos listas alternadamente
lista_a = [1, 2, 3]
lista_b = ['a', 'b', 'c']
combinada = []
for i in range(len(lista_a)):
    combinada.append(lista_a[i])
    combinada.append(lista_b[i])
print(f"\n3. Lista A: {lista_a}, Lista B: {lista_b}")
print(f"   Combinada: {combinada}")

# 4. Filtrar números mayores que 10
numeros = [5, 12, 8, 18, 3, 21, 9]
mayores = [n for n in numeros if n > 10]
print(f"\n4. Números: {numeros}")
print(f"   Mayores que 10: {mayores}")

# 5. Invertir cada palabra en una lista
palabras = ["python", "java", "javascript"]
invertidas = [palabra[::-1] for palabra in palabras]
print(f"\n5. Palabras: {palabras}")
print(f"   Invertidas: {invertidas}")
