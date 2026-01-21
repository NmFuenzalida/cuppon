"""
FUNDAMENTOS DE PYTHON - VARIABLES Y TIPOS DE DATOS
===================================================

En Python, las variables son contenedores para almacenar valores.
No necesitas declarar el tipo de variable, Python lo infiere automáticamente.
"""

# ========================================
# VARIABLES Y ASIGNACIÓN
# ========================================

# Asignación básica
nombre = "Juan"
edad = 25
altura = 1.75
es_estudiante = True

print("=== VARIABLES BÁSICAS ===")
print(f"Nombre: {nombre}")
print(f"Edad: {edad}")
print(f"Altura: {altura}m")
print(f"Es estudiante: {es_estudiante}")

# ========================================
# TIPOS DE DATOS BÁSICOS
# ========================================

print("\n=== TIPOS DE DATOS ===")

# Enteros (int)
numero_entero = 42
print(f"Entero: {numero_entero}, tipo: {type(numero_entero)}")

# Flotantes (float)
numero_decimal = 3.14159
print(f"Flotante: {numero_decimal}, tipo: {type(numero_decimal)}")

# Cadenas de texto (str)
mensaje = "Hola, Python!"
print(f"Cadena: {mensaje}, tipo: {type(mensaje)}")

# Booleanos (bool)
verdadero = True
falso = False
print(f"Booleano: {verdadero}, tipo: {type(verdadero)}")

# ========================================
# OPERACIONES CON STRINGS
# ========================================

print("\n=== OPERACIONES CON STRINGS ===")

nombre_completo = "Ana"
apellido = "García"

# Concatenación
nombre_completo = nombre_completo + " " + apellido
print(f"Nombre completo: {nombre_completo}")

# Repetición
saludo = "Hola! " * 3
print(saludo)

# Métodos comunes
texto = "python es genial"
print(f"Mayúsculas: {texto.upper()}")
print(f"Capitalizado: {texto.capitalize()}")
print(f"Título: {texto.title()}")
print(f"Longitud: {len(texto)} caracteres")

# ========================================
# CONVERSIÓN DE TIPOS (TYPE CASTING)
# ========================================

print("\n=== CONVERSIÓN DE TIPOS ===")

# String a número
edad_str = "30"
edad_num = int(edad_str)
print(f"'{edad_str}' (string) convertido a {edad_num} (int)")

# Número a string
precio = 19.99
precio_str = str(precio)
print(f"{precio} (float) convertido a '{precio_str}' (string)")

# Float a int (trunca los decimales)
pi = 3.14159
pi_entero = int(pi)
print(f"{pi} (float) convertido a {pi_entero} (int)")

# ========================================
# MÚLTIPLES ASIGNACIONES
# ========================================

print("\n=== MÚLTIPLES ASIGNACIONES ===")

# Asignación múltiple en una línea
x, y, z = 10, 20, 30
print(f"x={x}, y={y}, z={z}")

# Mismo valor a múltiples variables
a = b = c = 100
print(f"a={a}, b={b}, c={c}")

# Intercambio de valores (sin variable temporal)
primero = 1
segundo = 2
print(f"Antes: primero={primero}, segundo={segundo}")
primero, segundo = segundo, primero
print(f"Después: primero={primero}, segundo={segundo}")

# ========================================
# CONSTANTES (por convención)
# ========================================

# En Python, usamos MAYÚSCULAS para indicar constantes
# (aunque técnicamente pueden ser modificadas)
PI = 3.14159
GRAVEDAD = 9.8
VELOCIDAD_LUZ = 299792458  # m/s

print("\n=== CONSTANTES ===")
print(f"Pi: {PI}")
print(f"Gravedad: {GRAVEDAD} m/s²")
print(f"Velocidad de la luz: {VELOCIDAD_LUZ} m/s")

# ========================================
# EJERCICIOS PRÁCTICOS
# ========================================

print("\n=== EJERCICIOS ===")
print("1. Crea variables con tu información personal")
print("2. Convierte tu edad de string a int")
print("3. Crea un mensaje de bienvenida usando f-strings")
print("4. Intercambia dos variables sin usar una tercera variable")

# Ejemplo de solución:
mi_nombre = "Carlos"
mi_edad_str = "28"
mi_edad = int(mi_edad_str)
mi_ciudad = "Madrid"

mensaje_bienvenida = f"Hola, soy {mi_nombre}, tengo {mi_edad} años y vivo en {mi_ciudad}"
print(f"\nMensaje: {mensaje_bienvenida}")
