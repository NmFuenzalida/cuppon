"""
FUNDAMENTOS DE PYTHON - OPERADORES
====================================

Los operadores son símbolos que realizan operaciones sobre variables y valores.
"""

# ========================================
# OPERADORES ARITMÉTICOS
# ========================================

print("=== OPERADORES ARITMÉTICOS ===")

a = 10
b = 3

print(f"a = {a}, b = {b}")
print(f"Suma: {a} + {b} = {a + b}")
print(f"Resta: {a} - {b} = {a - b}")
print(f"Multiplicación: {a} * {b} = {a * b}")
print(f"División: {a} / {b} = {a / b}")  # Siempre retorna float
print(f"División entera: {a} // {b} = {a // b}")  # Sin decimales
print(f"Módulo (resto): {a} % {b} = {a % b}")
print(f"Potencia: {a} ** {b} = {a ** b}")

# ========================================
# OPERADORES DE COMPARACIÓN
# ========================================

print("\n=== OPERADORES DE COMPARACIÓN ===")

x = 5
y = 8

print(f"x = {x}, y = {y}")
print(f"x == y: {x == y}")  # Igual a
print(f"x != y: {x != y}")  # Diferente de
print(f"x > y: {x > y}")    # Mayor que
print(f"x < y: {x < y}")    # Menor que
print(f"x >= y: {x >= y}")  # Mayor o igual
print(f"x <= y: {x <= y}")  # Menor o igual

# ========================================
# OPERADORES LÓGICOS
# ========================================

print("\n=== OPERADORES LÓGICOS ===")

p = True
q = False

print(f"p = {p}, q = {q}")
print(f"p and q: {p and q}")  # AND: ambos deben ser True
print(f"p or q: {p or q}")    # OR: al menos uno debe ser True
print(f"not p: {not p}")      # NOT: invierte el valor

# Ejemplo práctico
edad = 20
tiene_licencia = True

puede_conducir = edad >= 18 and tiene_licencia
print(f"\nEdad: {edad}, Tiene licencia: {tiene_licencia}")
print(f"Puede conducir: {puede_conducir}")

# ========================================
# OPERADORES DE ASIGNACIÓN
# ========================================

print("\n=== OPERADORES DE ASIGNACIÓN ===")

numero = 10
print(f"Inicial: {numero}")

numero += 5  # numero = numero + 5
print(f"Después de += 5: {numero}")

numero -= 3  # numero = numero - 3
print(f"Después de -= 3: {numero}")

numero *= 2  # numero = numero * 2
print(f"Después de *= 2: {numero}")

numero /= 4  # numero = numero / 4
print(f"Después de /= 4: {numero}")

numero **= 2  # numero = numero ** 2
print(f"Después de **= 2: {numero}")

# ========================================
# OPERADORES DE IDENTIDAD
# ========================================

print("\n=== OPERADORES DE IDENTIDAD ===")

lista1 = [1, 2, 3]
lista2 = [1, 2, 3]
lista3 = lista1

print(f"lista1 is lista2: {lista1 is lista2}")  # False (diferentes objetos)
print(f"lista1 is lista3: {lista1 is lista3}")  # True (mismo objeto)
print(f"lista1 == lista2: {lista1 == lista2}")  # True (mismo contenido)

# ========================================
# OPERADORES DE MEMBRESÍA
# ========================================

print("\n=== OPERADORES DE MEMBRESÍA ===")

frutas = ["manzana", "banana", "naranja"]

print(f"Lista de frutas: {frutas}")
print(f"'manzana' in frutas: {'manzana' in frutas}")
print(f"'uva' in frutas: {'uva' in frutas}")
print(f"'uva' not in frutas: {'uva' not in frutas}")

texto = "Python es genial"
print(f"\nTexto: '{texto}'")
print(f"'Python' in texto: {'Python' in texto}")
print(f"'Java' in texto: {'Java' in texto}")

# ========================================
# PRECEDENCIA DE OPERADORES
# ========================================

print("\n=== PRECEDENCIA DE OPERADORES ===")

resultado1 = 2 + 3 * 4  # Multiplicación primero
print(f"2 + 3 * 4 = {resultado1}")

resultado2 = (2 + 3) * 4  # Paréntesis primero
print(f"(2 + 3) * 4 = {resultado2}")

resultado3 = 10 + 5 * 2 ** 3 - 4
print(f"10 + 5 * 2 ** 3 - 4 = {resultado3}")
print("Orden: 2**3=8, 5*8=40, 10+40=50, 50-4=46")

# ========================================
# EJERCICIOS PRÁCTICOS
# ========================================

print("\n=== EJERCICIOS ===")

# 1. Calcular el área y perímetro de un rectángulo
base = 5
altura = 3
area = base * altura
perimetro = 2 * (base + altura)
print(f"\n1. Rectángulo: base={base}, altura={altura}")
print(f"   Área: {area}")
print(f"   Perímetro: {perimetro}")

# 2. Verificar si un número es par
numero = 15
es_par = numero % 2 == 0
print(f"\n2. ¿{numero} es par? {es_par}")

# 3. Calcular el promedio de tres números
nota1, nota2, nota3 = 8.5, 7.0, 9.0
promedio = (nota1 + nota2 + nota3) / 3
print(f"\n3. Notas: {nota1}, {nota2}, {nota3}")
print(f"   Promedio: {promedio:.2f}")

# 4. Conversión de temperatura (Celsius a Fahrenheit)
celsius = 25
fahrenheit = (celsius * 9/5) + 32
print(f"\n4. {celsius}°C = {fahrenheit}°F")

# 5. Verificar si un número está en un rango
numero = 15
en_rango = 10 <= numero <= 20
print(f"\n5. ¿{numero} está entre 10 y 20? {en_rango}")
