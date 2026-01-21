"""
FUNCIONES Y MÓDULOS - FUNCIONES
=================================

Las funciones son bloques de código reutilizables que realizan una tarea específica.
"""

# ========================================
# FUNCIONES BÁSICAS
# ========================================

print("=== FUNCIONES BÁSICAS ===")

# Función simple sin parámetros
def saludar():
    print("¡Hola, mundo!")

saludar()

# Función con parámetros
def saludar_persona(nombre):
    print(f"¡Hola, {nombre}!")

saludar_persona("Ana")

# Función con return
def sumar(a, b):
    return a + b

resultado = sumar(5, 3)
print(f"5 + 3 = {resultado}")

# ========================================
# PARÁMETROS POR DEFECTO
# ========================================

print("\n=== PARÁMETROS POR DEFECTO ===")

def saludar_con_mensaje(nombre, mensaje="Buenos días"):
    return f"{mensaje}, {nombre}!"

print(saludar_con_mensaje("Carlos"))
print(saludar_con_mensaje("Elena", "Buenas tardes"))

# ========================================
# ARGUMENTOS POSICIONALES Y POR NOMBRE
# ========================================

print("\n=== ARGUMENTOS ===")

def presentar(nombre, edad, ciudad):
    return f"{nombre} tiene {edad} años y vive en {ciudad}"

# Argumentos posicionales
print(presentar("María", 25, "Madrid"))

# Argumentos por nombre (keyword arguments)
print(presentar(ciudad="Barcelona", nombre="Juan", edad=30))

# Mezcla (posicionales primero)
print(presentar("Laura", edad=28, ciudad="Valencia"))

# ========================================
# *args Y **kwargs
# ========================================

print("\n=== *args Y **kwargs ===")

# *args - número variable de argumentos posicionales
def sumar_todos(*numeros):
    return sum(numeros)

print(f"Suma: {sumar_todos(1, 2, 3, 4, 5)}")

# **kwargs - número variable de argumentos por nombre
def mostrar_info(**datos):
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")

print("\nInformación del usuario:")
mostrar_info(nombre="Pedro", edad=35, profesion="Ingeniero")

# Combinación de todo
def funcion_completa(arg1, arg2, *args, kwarg1="default", **kwargs):
    print(f"arg1: {arg1}")
    print(f"arg2: {arg2}")
    print(f"args: {args}")
    print(f"kwarg1: {kwarg1}")
    print(f"kwargs: {kwargs}")

print("\nFunción completa:")
funcion_completa(1, 2, 3, 4, 5, kwarg1="modificado", extra1="a", extra2="b")

# ========================================
# FUNCIONES LAMBDA
# ========================================

print("\n=== FUNCIONES LAMBDA ===")

# Lambda básica
cuadrado = lambda x: x ** 2
print(f"Cuadrado de 5: {cuadrado(5)}")

# Lambda con múltiples parámetros
sumar = lambda a, b: a + b
print(f"10 + 20 = {sumar(10, 20)}")

# Lambda con map()
numeros = [1, 2, 3, 4, 5]
cuadrados = list(map(lambda x: x**2, numeros))
print(f"Cuadrados: {cuadrados}")

# Lambda con filter()
pares = list(filter(lambda x: x % 2 == 0, numeros))
print(f"Pares: {pares}")

# Lambda con sorted()
palabras = ["python", "java", "c", "javascript"]
ordenadas = sorted(palabras, key=lambda x: len(x))
print(f"Ordenadas por longitud: {ordenadas}")

# ========================================
# SCOPE (ALCANCE) DE VARIABLES
# ========================================

print("\n=== SCOPE DE VARIABLES ===")

# Variable global
global_var = "Soy global"

def funcion_scope():
    # Variable local
    local_var = "Soy local"
    print(f"Dentro: {global_var}")
    print(f"Dentro: {local_var}")

funcion_scope()
print(f"Fuera: {global_var}")
# print(local_var)  # Error: local_var no existe aquí

# Modificar variable global
contador = 0

def incrementar():
    global contador
    contador += 1

incrementar()
incrementar()
print(f"Contador: {contador}")

# ========================================
# FUNCIONES COMO OBJETOS
# ========================================

print("\n=== FUNCIONES COMO OBJETOS ===")

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

def aplicar_operacion(func, x, y):
    return func(x, y)

print(f"10 * 5 = {aplicar_operacion(multiplicar, 10, 5)}")
print(f"10 / 5 = {aplicar_operacion(dividir, 10, 5)}")

# ========================================
# FUNCIONES RECURSIVAS
# ========================================

print("\n=== FUNCIONES RECURSIVAS ===")

# Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(f"Factorial de 5: {factorial(5)}")

# Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(f"Fibonacci(7): {fibonacci(7)}")

# ========================================
# DECORADORES BÁSICOS
# ========================================

print("\n=== DECORADORES ===")

def mi_decorador(func):
    def wrapper():
        print("--- Antes de la función ---")
        func()
        print("--- Después de la función ---")
    return wrapper

@mi_decorador
def decir_hola():
    print("¡Hola!")

decir_hola()

# ========================================
# DOCSTRINGS
# ========================================

print("\n=== DOCSTRINGS ===")

def calcular_area_circulo(radio):
    """
    Calcula el área de un círculo.

    Args:
        radio (float): El radio del círculo

    Returns:
        float: El área del círculo
    """
    import math
    return math.pi * radio ** 2

print(f"Área de círculo (r=5): {calcular_area_circulo(5):.2f}")
print(f"\nDocstring: {calcular_area_circulo.__doc__}")

# ========================================
# EJERCICIOS PRÁCTICOS
# ========================================

print("\n=== EJERCICIOS ===")

# 1. Función para verificar si un número es primo
def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print(f"\n1. ¿17 es primo? {es_primo(17)}")
print(f"   ¿20 es primo? {es_primo(20)}")

# 2. Función para invertir una cadena
def invertir_cadena(texto):
    return texto[::-1]

print(f"\n2. Invertir 'Python': {invertir_cadena('Python')}")

# 3. Función para contar vocales
def contar_vocales(texto):
    vocales = "aeiouáéíóúAEIOUÁÉÍÓÚ"
    return sum(1 for char in texto if char in vocales)

print(f"\n3. Vocales en 'Programación': {contar_vocales('Programación')}")

# 4. Función para encontrar el máximo sin usar max()
def encontrar_max(*numeros):
    if not numeros:
        return None
    maximo = numeros[0]
    for num in numeros[1:]:
        if num > maximo:
            maximo = num
    return maximo

print(f"\n4. Máximo de [3, 7, 2, 9, 5]: {encontrar_max(3, 7, 2, 9, 5)}")

# 5. Función para calcular promedio de lista
def promedio(lista):
    if not lista:
        return 0
    return sum(lista) / len(lista)

notas = [8.5, 7.0, 9.0, 6.5, 8.0]
print(f"\n5. Promedio de {notas}: {promedio(notas):.2f}")
