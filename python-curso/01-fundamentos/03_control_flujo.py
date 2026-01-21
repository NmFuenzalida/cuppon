"""
FUNDAMENTOS DE PYTHON - CONTROL DE FLUJO
=========================================

El control de flujo permite tomar decisiones y repetir acciones en tu código.
"""

# ========================================
# CONDICIONALES IF-ELIF-ELSE
# ========================================

print("=== CONDICIONALES ===")

# If simple
edad = 18
if edad >= 18:
    print("Eres mayor de edad")

# If-else
temperatura = 25
if temperatura > 30:
    print("Hace calor")
else:
    print("Clima agradable")

# If-elif-else (múltiples condiciones)
calificacion = 85

if calificacion >= 90:
    letra = "A"
elif calificacion >= 80:
    letra = "B"
elif calificacion >= 70:
    letra = "C"
elif calificacion >= 60:
    letra = "D"
else:
    letra = "F"

print(f"Calificación: {calificacion} = {letra}")

# Condiciones anidadas
edad = 20
tiene_licencia = True

if edad >= 18:
    if tiene_licencia:
        print("\nPuedes conducir")
    else:
        print("\nNecesitas una licencia")
else:
    print("\nEres menor de edad")

# Operador ternario (condicional en una línea)
edad = 16
mensaje = "Mayor de edad" if edad >= 18 else "Menor de edad"
print(f"\n{mensaje}")

# ========================================
# BUCLE WHILE
# ========================================

print("\n=== BUCLE WHILE ===")

# While básico
contador = 1
print("Contando del 1 al 5:")
while contador <= 5:
    print(contador, end=" ")
    contador += 1
print()

# While con break (salir del bucle)
numero = 1
print("\nBuscando el primer múltiplo de 7 mayor a 50:")
while True:
    if numero > 50 and numero % 7 == 0:
        print(f"Encontrado: {numero}")
        break
    numero += 1

# While con continue (saltar a la siguiente iteración)
contador = 0
print("\nNúmeros impares del 1 al 10:")
while contador < 10:
    contador += 1
    if contador % 2 == 0:
        continue  # Saltar los pares
    print(contador, end=" ")
print()

# ========================================
# BUCLE FOR
# ========================================

print("\n=== BUCLE FOR ===")

# For con range()
print("Números del 1 al 5:")
for i in range(1, 6):
    print(i, end=" ")
print()

# For con lista
frutas = ["manzana", "banana", "naranja", "uva"]
print("\nFrutas:")
for fruta in frutas:
    print(f"- {fruta}")

# For con enumerate (índice y valor)
print("\nFrutas con índice:")
for indice, fruta in enumerate(frutas):
    print(f"{indice}: {fruta}")

# For con range() - diferentes formas
print("\nNúmeros pares del 0 al 10:")
for i in range(0, 11, 2):  # inicio, fin, paso
    print(i, end=" ")
print()

# For con break y continue
print("\nBuscando la primera 'a' en una lista:")
letras = ['x', 'y', 'a', 'b', 'c']
for letra in letras:
    if letra == 'a':
        print(f"¡Encontrada: {letra}!")
        break
    print(f"No es 'a': {letra}")

# ========================================
# BUCLES ANIDADOS
# ========================================

print("\n=== BUCLES ANIDADOS ===")

# Tabla de multiplicar
print("Tabla de multiplicar (1-3):")
for i in range(1, 4):
    for j in range(1, 4):
        resultado = i * j
        print(f"{i} x {j} = {resultado:2d}", end="  ")
    print()  # Nueva línea después de cada fila

# Patrón de asteriscos
print("\nPirámide de asteriscos:")
for i in range(1, 6):
    print("*" * i)

# ========================================
# ELSE CON BUCLES
# ========================================

print("\n=== ELSE CON BUCLES ===")

# Else se ejecuta si el bucle NO termina con break
numeros = [2, 4, 6, 8]
print(f"Buscando número impar en {numeros}:")
for num in numeros:
    if num % 2 != 0:
        print(f"Encontrado impar: {num}")
        break
else:
    print("No se encontraron números impares")

# ========================================
# PASS (declaración nula)
# ========================================

print("\n=== PASS ===")

# Pass se usa como placeholder
for i in range(5):
    if i == 3:
        pass  # TODO: implementar lógica más tarde
    else:
        print(i, end=" ")
print()

# ========================================
# EJERCICIOS PRÁCTICOS
# ========================================

print("\n=== EJERCICIOS ===")

# 1. Encontrar números primos del 1 al 20
print("\n1. Números primos del 1 al 20:")
for num in range(2, 21):
    es_primo = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            es_primo = False
            break
    if es_primo:
        print(num, end=" ")
print()

# 2. Calcular factorial
numero = 5
factorial = 1
for i in range(1, numero + 1):
    factorial *= i
print(f"\n2. Factorial de {numero} = {factorial}")

# 3. Suma de números del 1 al 100
suma = 0
for i in range(1, 101):
    suma += i
print(f"\n3. Suma de 1 a 100 = {suma}")

# 4. Contar vocales en una palabra
palabra = "programacion"
vocales = "aeiou"
contador_vocales = 0
for letra in palabra:
    if letra.lower() in vocales:
        contador_vocales += 1
print(f"\n4. '{palabra}' tiene {contador_vocales} vocales")

# 5. FizzBuzz (1-15)
print("\n5. FizzBuzz:")
for i in range(1, 16):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz", end=" ")
    elif i % 3 == 0:
        print("Fizz", end=" ")
    elif i % 5 == 0:
        print("Buzz", end=" ")
    else:
        print(i, end=" ")
print()
