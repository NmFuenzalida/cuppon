"""
ESTRUCTURAS DE DATOS - DICCIONARIOS
====================================

Los diccionarios son colecciones no ordenadas de pares clave-valor.
Son mutables y muy eficientes para búsquedas.
"""

# ========================================
# CREACIÓN DE DICCIONARIOS
# ========================================

print("=== CREACIÓN DE DICCIONARIOS ===")

# Diccionario vacío
vacio = {}
otro_vacio = dict()

# Diccionario con datos
persona = {
    "nombre": "Ana",
    "edad": 28,
    "ciudad": "Barcelona",
    "profesion": "Ingeniera"
}

print(f"Persona: {persona}")

# Diferentes tipos de claves y valores
mixto = {
    1: "uno",
    "dos": 2,
    (3, 4): "tupla como clave",
    "lista": [1, 2, 3]
}
print(f"Mixto: {mixto}")

# ========================================
# ACCESO A ELEMENTOS
# ========================================

print("\n=== ACCESO A ELEMENTOS ===")

estudiante = {
    "nombre": "Carlos",
    "edad": 20,
    "carrera": "Informática",
    "promedio": 8.5
}

# Acceso con corchetes
print(f"Nombre: {estudiante['nombre']}")
print(f"Promedio: {estudiante['promedio']}")

# Acceso con get() - más seguro
print(f"Edad: {estudiante.get('edad')}")
print(f"Email: {estudiante.get('email', 'No disponible')}")  # valor por defecto

# ========================================
# MODIFICAR Y AGREGAR ELEMENTOS
# ========================================

print("\n=== MODIFICAR Y AGREGAR ===")

libro = {
    "titulo": "Python 101",
    "autor": "John Doe",
    "año": 2020
}

print(f"Original: {libro}")

# Modificar valor existente
libro["año"] = 2021
print(f"Año actualizado: {libro}")

# Agregar nuevo elemento
libro["paginas"] = 350
print(f"Con páginas: {libro}")

# update() - actualizar múltiples elementos
libro.update({"precio": 29.99, "isbn": "123-456"})
print(f"Actualizado: {libro}")

# ========================================
# ELIMINAR ELEMENTOS
# ========================================

print("\n=== ELIMINAR ELEMENTOS ===")

inventario = {
    "manzanas": 50,
    "bananas": 30,
    "naranjas": 40,
    "peras": 20
}

print(f"Original: {inventario}")

# pop() - elimina y retorna el valor
bananas = inventario.pop("bananas")
print(f"Eliminadas {bananas} bananas: {inventario}")

# popitem() - elimina y retorna el último par (Python 3.7+)
ultimo = inventario.popitem()
print(f"Último eliminado: {ultimo}, inventario: {inventario}")

# del - eliminar por clave
del inventario["manzanas"]
print(f"Sin manzanas: {inventario}")

# clear() - vaciar diccionario
inventario.clear()
print(f"Después de clear(): {inventario}")

# ========================================
# MÉTODOS ÚTILES
# ========================================

print("\n=== MÉTODOS ÚTILES ===")

calificaciones = {
    "matemáticas": 9,
    "física": 8,
    "química": 7,
    "historia": 8.5
}

# keys() - obtener todas las claves
print(f"Materias: {list(calificaciones.keys())}")

# values() - obtener todos los valores
print(f"Notas: {list(calificaciones.values())}")

# items() - obtener pares clave-valor
print(f"Items: {list(calificaciones.items())}")

# len() - número de elementos
print(f"Número de materias: {len(calificaciones)}")

# in - verificar si existe una clave
print(f"¿Hay matemáticas? {'matemáticas' in calificaciones}")
print(f"¿Hay inglés? {'inglés' in calificaciones}")

# ========================================
# ITERAR SOBRE DICCIONARIOS
# ========================================

print("\n=== ITERAR SOBRE DICCIONARIOS ===")

producto = {
    "nombre": "Laptop",
    "marca": "Dell",
    "precio": 899.99,
    "stock": 15
}

# Iterar sobre claves
print("Solo claves:")
for clave in producto:
    print(f"  {clave}")

# Iterar sobre valores
print("\nSolo valores:")
for valor in producto.values():
    print(f"  {valor}")

# Iterar sobre pares clave-valor
print("\nPares clave-valor:")
for clave, valor in producto.items():
    print(f"  {clave}: {valor}")

# ========================================
# DICCIONARIOS ANIDADOS
# ========================================

print("\n=== DICCIONARIOS ANIDADOS ===")

empresa = {
    "nombre": "TechCorp",
    "empleados": {
        "001": {
            "nombre": "Ana García",
            "puesto": "CEO",
            "salario": 100000
        },
        "002": {
            "nombre": "Carlos López",
            "puesto": "Desarrollador",
            "salario": 60000
        }
    },
    "oficinas": ["Madrid", "Barcelona", "Valencia"]
}

print(f"Empresa: {empresa['nombre']}")
print(f"CEO: {empresa['empleados']['001']['nombre']}")
print(f"Oficinas: {empresa['oficinas']}")

# ========================================
# COMPRENSIONES DE DICCIONARIOS
# ========================================

print("\n=== COMPRENSIONES DE DICCIONARIOS ===")

# Crear diccionario de cuadrados
cuadrados = {x: x**2 for x in range(1, 6)}
print(f"Cuadrados: {cuadrados}")

# Con condición
pares = {x: x**2 for x in range(1, 11) if x % 2 == 0}
print(f"Cuadrados de pares: {pares}")

# Invertir diccionario (clave ↔ valor)
original = {"a": 1, "b": 2, "c": 3}
invertido = {valor: clave for clave, valor in original.items()}
print(f"Original: {original}")
print(f"Invertido: {invertido}")

# Transformar valores
precios = {"manzana": 1.5, "banana": 0.8, "naranja": 1.2}
con_iva = {fruta: precio * 1.21 for fruta, precio in precios.items()}
print(f"Precios con IVA: {con_iva}")

# ========================================
# FUSIONAR DICCIONARIOS
# ========================================

print("\n=== FUSIONAR DICCIONARIOS ===")

dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

# Método 1: update()
fusionado1 = dict1.copy()
fusionado1.update(dict2)
print(f"Con update(): {fusionado1}")

# Método 2: desempaquetado (Python 3.5+)
fusionado2 = {**dict1, **dict2}
print(f"Con desempaquetado: {fusionado2}")

# Método 3: operador | (Python 3.9+)
fusionado3 = dict1 | dict2
print(f"Con operador |: {fusionado3}")

# ========================================
# VALORES POR DEFECTO
# ========================================

print("\n=== VALORES POR DEFECTO ===")

# setdefault() - obtener valor o establecer por defecto
configuracion = {"tema": "oscuro", "idioma": "es"}
print(f"Tema: {configuracion.setdefault('tema', 'claro')}")
print(f"Fuente: {configuracion.setdefault('fuente', 'Arial')}")
print(f"Config actualizada: {configuracion}")

# defaultdict - diccionario con valores por defecto
from collections import defaultdict

# Contar ocurrencias de palabras
texto = "python es genial python es poderoso"
palabras = texto.split()
contador = defaultdict(int)

for palabra in palabras:
    contador[palabra] += 1

print(f"\nContador de palabras: {dict(contador)}")

# ========================================
# EJERCICIOS PRÁCTICOS
# ========================================

print("\n=== EJERCICIOS ===")

# 1. Contar frecuencia de caracteres
texto = "programacion"
frecuencia = {}
for char in texto:
    frecuencia[char] = frecuencia.get(char, 0) + 1
print(f"\n1. Frecuencia en '{texto}':")
for char, count in sorted(frecuencia.items()):
    print(f"   '{char}': {count}")

# 2. Filtrar diccionario por valor
estudiantes = {
    "Ana": 8.5,
    "Carlos": 6.0,
    "Elena": 9.0,
    "David": 5.5
}
aprobados = {nombre: nota for nombre, nota in estudiantes.items() if nota >= 7}
print(f"\n2. Estudiantes aprobados: {aprobados}")

# 3. Agrupar por categoría
productos = [
    {"nombre": "Manzana", "categoria": "Fruta"},
    {"nombre": "Zanahoria", "categoria": "Verdura"},
    {"nombre": "Banana", "categoria": "Fruta"},
    {"nombre": "Lechuga", "categoria": "Verdura"}
]

agrupados = {}
for producto in productos:
    categoria = producto["categoria"]
    if categoria not in agrupados:
        agrupados[categoria] = []
    agrupados[categoria].append(producto["nombre"])

print(f"\n3. Productos agrupados:")
for categoria, items in agrupados.items():
    print(f"   {categoria}: {items}")

# 4. Encontrar la clave con el valor máximo
ventas = {"enero": 1200, "febrero": 1500, "marzo": 1100, "abril": 1800}
mes_max = max(ventas, key=ventas.get)
print(f"\n4. Mes con más ventas: {mes_max} (${ventas[mes_max]})")

# 5. Crear diccionario desde dos listas
claves = ["nombre", "edad", "ciudad"]
valores = ["María", 25, "Sevilla"]
persona = dict(zip(claves, valores))
print(f"\n5. Persona creada: {persona}")
