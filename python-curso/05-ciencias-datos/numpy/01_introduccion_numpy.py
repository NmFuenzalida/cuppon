"""
CIENCIAS DE DATOS - INTRODUCCIÓN A NUMPY
=========================================

NumPy (Numerical Python) es la biblioteca fundamental para computación científica en Python.
Proporciona arrays multidimensionales y funciones matemáticas de alto rendimiento.

Instalación: pip install numpy
"""

import numpy as np

# ========================================
# CREAR ARRAYS
# ========================================

print("=== CREAR ARRAYS ===")

# Array desde lista
arr1 = np.array([1, 2, 3, 4, 5])
print(f"Array 1D: {arr1}")

# Array 2D (matriz)
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print(f"Array 2D:\n{arr2}")

# Arrays especiales
ceros = np.zeros((3, 4))
print(f"\nArray de ceros (3x4):\n{ceros}")

unos = np.ones((2, 3))
print(f"\nArray de unos (2x3):\n{unos}")

# Array con valores en un rango
rango = np.arange(0, 10, 2)  # inicio, fin, paso
print(f"\nRango (0 a 10, paso 2): {rango}")

# Array con valores equiespaciados
linspace = np.linspace(0, 1, 5)  # inicio, fin, cantidad
print(f"Linspace (0 a 1, 5 valores): {linspace}")

# Array con valores aleatorios
aleatorios = np.random.rand(3, 3)  # valores entre 0 y 1
print(f"\nArray aleatorio (3x3):\n{aleatorios}")

# Array identidad
identidad = np.eye(4)
print(f"\nMatriz identidad (4x4):\n{identidad}")

# ========================================
# ATRIBUTOS DE ARRAYS
# ========================================

print("\n=== ATRIBUTOS DE ARRAYS ===")

arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
print(f"Array:\n{arr}")
print(f"Forma (shape): {arr.shape}")
print(f"Dimensiones (ndim): {arr.ndim}")
print(f"Tamaño (size): {arr.size}")
print(f"Tipo de datos (dtype): {arr.dtype}")

# ========================================
# INDEXACIÓN Y SLICING
# ========================================

print("\n=== INDEXACIÓN Y SLICING ===")

arr = np.array([10, 20, 30, 40, 50, 60])
print(f"Array: {arr}")
print(f"Elemento 0: {arr[0]}")
print(f"Último elemento: {arr[-1]}")
print(f"Primeros 3: {arr[:3]}")
print(f"Del 2 al 4: {arr[2:5]}")

# Array 2D
matriz = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"\nMatriz:\n{matriz}")
print(f"Elemento [1,2]: {matriz[1, 2]}")  # fila 1, columna 2
print(f"Primera fila: {matriz[0]}")
print(f"Segunda columna: {matriz[:, 1]}")
print(f"Submatriz 2x2:\n{matriz[:2, :2]}")

# ========================================
# OPERACIONES ARITMÉTICAS
# ========================================

print("\n=== OPERACIONES ARITMÉTICAS ===")

a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])

print(f"a = {a}")
print(f"b = {b}")
print(f"a + b = {a + b}")
print(f"a - b = {a - b}")
print(f"a * b = {a * b}")  # Multiplicación elemento a elemento
print(f"a / b = {a / b}")
print(f"a ** 2 = {a ** 2}")

# Operaciones con escalar
print(f"\na + 10 = {a + 10}")
print(f"a * 2 = {a * 2}")

# ========================================
# FUNCIONES MATEMÁTICAS
# ========================================

print("\n=== FUNCIONES MATEMÁTICAS ===")

arr = np.array([1, 4, 9, 16, 25])
print(f"Array: {arr}")
print(f"Raíz cuadrada: {np.sqrt(arr)}")
print(f"Exponencial: {np.exp([1, 2, 3])}")
print(f"Logaritmo: {np.log([1, 10, 100])}")

# Trigonometría
angulos = np.array([0, np.pi/2, np.pi])
print(f"\nÁngulos: {angulos}")
print(f"Seno: {np.sin(angulos)}")
print(f"Coseno: {np.cos(angulos)}")

# ========================================
# ESTADÍSTICA
# ========================================

print("\n=== ESTADÍSTICA ===")

datos = np.array([2, 4, 6, 8, 10, 12, 14])
print(f"Datos: {datos}")
print(f"Media: {np.mean(datos)}")
print(f"Mediana: {np.median(datos)}")
print(f"Desviación estándar: {np.std(datos):.2f}")
print(f"Varianza: {np.var(datos):.2f}")
print(f"Mínimo: {np.min(datos)}")
print(f"Máximo: {np.max(datos)}")
print(f"Suma: {np.sum(datos)}")

# Estadística por eje en arrays 2D
matriz = np.array([[1, 2, 3], [4, 5, 6]])
print(f"\nMatriz:\n{matriz}")
print(f"Suma por columnas (axis=0): {np.sum(matriz, axis=0)}")
print(f"Suma por filas (axis=1): {np.sum(matriz, axis=1)}")

# ========================================
# RESHAPE Y TRANSPOSE
# ========================================

print("\n=== RESHAPE Y TRANSPOSE ===")

# Reshape
arr = np.arange(12)
print(f"Array original: {arr}")
reshaped = arr.reshape(3, 4)
print(f"Reshape (3x4):\n{reshaped}")

# Transpose
print(f"Transpuesta:\n{reshaped.T}")

# Aplanar (flatten)
print(f"Aplanado: {reshaped.flatten()}")

# ========================================
# BROADCASTING
# ========================================

print("\n=== BROADCASTING ===")

# NumPy ajusta automáticamente las dimensiones
matriz = np.array([[1, 2, 3], [4, 5, 6]])
vector = np.array([10, 20, 30])

print(f"Matriz:\n{matriz}")
print(f"Vector: {vector}")
print(f"Matriz + Vector:\n{matriz + vector}")

# ========================================
# ÁLGEBRA LINEAL
# ========================================

print("\n=== ÁLGEBRA LINEAL ===")

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(f"Matriz A:\n{A}")
print(f"Matriz B:\n{B}")

# Multiplicación de matrices
print(f"\nA @ B (producto matricial):\n{np.dot(A, B)}")

# Determinante
print(f"Determinante de A: {np.linalg.det(A):.2f}")

# Inversa
print(f"Inversa de A:\n{np.linalg.inv(A)}")

# ========================================
# FILTRADO Y MÁSCARAS BOOLEANAS
# ========================================

print("\n=== FILTRADO ===")

arr = np.array([1, 5, 10, 15, 20, 25])
print(f"Array: {arr}")

# Máscara booleana
mask = arr > 10
print(f"Máscara (>10): {mask}")
print(f"Elementos >10: {arr[mask]}")

# Condiciones múltiples
mask2 = (arr > 5) & (arr < 20)
print(f"Elementos entre 5 y 20: {arr[mask2]}")

# ========================================
# EJERCICIOS PRÁCTICOS
# ========================================

print("\n=== EJERCICIOS ===")

# 1. Crear matriz de temperaturas y calcular estadísticas
temperaturas = np.array([
    [20, 22, 25, 23],  # Lunes a Jueves
    [18, 21, 24, 22],  # Semana 2
    [19, 20, 23, 25]   # Semana 3
])
print("\n1. Temperaturas semanales:")
print(f"   Media total: {np.mean(temperaturas):.2f}°C")
print(f"   Temp. máxima: {np.max(temperaturas)}°C")
print(f"   Media por día: {np.mean(temperaturas, axis=0)}")

# 2. Crear matriz de multiplicación
n = 5
tabla = np.outer(np.arange(1, n+1), np.arange(1, n+1))
print(f"\n2. Tabla de multiplicar ({n}x{n}):")
print(tabla)

# 3. Normalizar datos (escala 0-1)
datos = np.array([10, 20, 30, 40, 50])
normalizados = (datos - np.min(datos)) / (np.max(datos) - np.min(datos))
print(f"\n3. Datos: {datos}")
print(f"   Normalizados: {normalizados}")

# 4. Crear array de números pares del 0 al 20
pares = np.arange(0, 21, 2)
print(f"\n4. Números pares: {pares}")

# 5. Encontrar índices de valores que cumplen condición
arr = np.array([5, 12, 8, 18, 3, 21, 9])
indices = np.where(arr > 10)
print(f"\n5. Array: {arr}")
print(f"   Índices de valores >10: {indices[0]}")
print(f"   Valores >10: {arr[indices]}")

print("\n=== ¡Domina NumPy para análisis numérico eficiente! ===")
