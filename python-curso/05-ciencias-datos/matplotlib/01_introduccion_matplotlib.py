"""
CIENCIAS DE DATOS - INTRODUCCIÓN A MATPLOTLIB
==============================================

Matplotlib es la biblioteca principal para visualización de datos en Python.
Permite crear gráficos estáticos, animados e interactivos.

Instalación: pip install matplotlib
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ========================================
# GRÁFICO DE LÍNEAS BÁSICO
# ========================================

print("=== GRÁFICO DE LÍNEAS ===")

# Datos
x = np.arange(0, 10, 0.5)
y = x ** 2

# Crear gráfico
plt.figure(figsize=(10, 6))
plt.plot(x, y)
plt.title('Función Cuadrática: y = x²')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.savefig('python-curso/05-ciencias-datos/matplotlib/01_linea_basica.png')
plt.close()
print("Gráfico guardado: 01_linea_basica.png")

# ========================================
# PERSONALIZAR GRÁFICOS
# ========================================

print("\n=== PERSONALIZACIÓN ===")

# Múltiples líneas
x = np.linspace(0, 2*np.pi, 100)

plt.figure(figsize=(12, 6))
plt.plot(x, np.sin(x), label='sen(x)', color='blue', linestyle='-', linewidth=2)
plt.plot(x, np.cos(x), label='cos(x)', color='red', linestyle='--', linewidth=2)
plt.plot(x, np.tan(x), label='tan(x)', color='green', linestyle=':', linewidth=2)

plt.title('Funciones Trigonométricas', fontsize=16, fontweight='bold')
plt.xlabel('x (radianes)', fontsize=12)
plt.ylabel('y', fontsize=12)
plt.legend(loc='upper right')
plt.grid(True, alpha=0.3)
plt.ylim(-2, 2)
plt.savefig('python-curso/05-ciencias-datos/matplotlib/02_trigonometricas.png', dpi=300)
plt.close()
print("Gráfico guardado: 02_trigonometricas.png")

# ========================================
# GRÁFICO DE DISPERSIÓN (SCATTER)
# ========================================

print("\n=== GRÁFICO DE DISPERSIÓN ===")

# Datos aleatorios
np.random.seed(42)
x = np.random.randn(100)
y = 2 * x + np.random.randn(100)
colores = np.random.rand(100)
tamaños = 100 * np.random.rand(100)

plt.figure(figsize=(10, 6))
scatter = plt.scatter(x, y, c=colores, s=tamaños, alpha=0.6, cmap='viridis')
plt.colorbar(scatter, label='Intensidad')
plt.title('Gráfico de Dispersión')
plt.xlabel('Variable X')
plt.ylabel('Variable Y')
plt.grid(True, alpha=0.3)
plt.savefig('python-curso/05-ciencias-datos/matplotlib/03_dispersion.png')
plt.close()
print("Gráfico guardado: 03_dispersion.png")

# ========================================
# GRÁFICO DE BARRAS
# ========================================

print("\n=== GRÁFICO DE BARRAS ===")

# Datos
categorias = ['Python', 'Java', 'JavaScript', 'C++', 'Go']
valores = [85, 70, 75, 60, 55]
colores_barras = ['#3776ab', '#f89820', '#f7df1e', '#00599c', '#00add8']

plt.figure(figsize=(10, 6))
barras = plt.bar(categorias, valores, color=colores_barras, edgecolor='black')

# Agregar valores sobre las barras
for i, (cat, val) in enumerate(zip(categorias, valores)):
    plt.text(i, val + 1, str(val), ha='center', fontweight='bold')

plt.title('Popularidad de Lenguajes de Programación', fontsize=14, fontweight='bold')
plt.xlabel('Lenguaje')
plt.ylabel('Popularidad (%)')
plt.ylim(0, 100)
plt.grid(axis='y', alpha=0.3)
plt.savefig('python-curso/05-ciencias-datos/matplotlib/04_barras.png')
plt.close()
print("Gráfico guardado: 04_barras.png")

# ========================================
# GRÁFICO DE BARRAS HORIZONTALES
# ========================================

print("\n=== BARRAS HORIZONTALES ===")

plt.figure(figsize=(10, 6))
plt.barh(categorias, valores, color=colores_barras, edgecolor='black')
plt.title('Popularidad de Lenguajes (Horizontal)')
plt.xlabel('Popularidad (%)')
plt.ylabel('Lenguaje')
plt.grid(axis='x', alpha=0.3)
plt.savefig('python-curso/05-ciencias-datos/matplotlib/05_barras_horizontal.png')
plt.close()
print("Gráfico guardado: 05_barras_horizontal.png")

# ========================================
# HISTOGRAMA
# ========================================

print("\n=== HISTOGRAMA ===")

# Datos de distribución normal
datos = np.random.randn(1000)

plt.figure(figsize=(10, 6))
plt.hist(datos, bins=30, color='skyblue', edgecolor='black', alpha=0.7)
plt.title('Distribución Normal', fontsize=14, fontweight='bold')
plt.xlabel('Valor')
plt.ylabel('Frecuencia')
plt.grid(axis='y', alpha=0.3)
plt.axvline(datos.mean(), color='red', linestyle='--', linewidth=2, label=f'Media: {datos.mean():.2f}')
plt.legend()
plt.savefig('python-curso/05-ciencias-datos/matplotlib/06_histograma.png')
plt.close()
print("Gráfico guardado: 06_histograma.png")

# ========================================
# GRÁFICO CIRCULAR (PIE)
# ========================================

print("\n=== GRÁFICO CIRCULAR ===")

# Datos de market share
labels = ['Windows', 'macOS', 'Linux', 'Otros']
sizes = [75, 15, 8, 2]
colors = ['#0078d4', '#a3aaae', '#fcc624', '#cccccc']
explode = (0.1, 0, 0, 0)  # Separar primera porción

plt.figure(figsize=(10, 8))
plt.pie(sizes, explode=explode, labels=labels, colors=colors,
        autopct='%1.1f%%', shadow=True, startangle=90)
plt.title('Market Share de Sistemas Operativos', fontsize=14, fontweight='bold')
plt.axis('equal')
plt.savefig('python-curso/05-ciencias-datos/matplotlib/07_circular.png')
plt.close()
print("Gráfico guardado: 07_circular.png")

# ========================================
# SUBPLOTS - MÚLTIPLES GRÁFICOS
# ========================================

print("\n=== SUBPLOTS ===")

fig, axs = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Dashboard de Datos', fontsize=16, fontweight='bold')

# Subplot 1: Línea
x = np.linspace(0, 10, 100)
axs[0, 0].plot(x, np.sin(x), 'b-', linewidth=2)
axs[0, 0].set_title('Función Seno')
axs[0, 0].grid(True, alpha=0.3)

# Subplot 2: Barras
categorias = ['A', 'B', 'C', 'D']
valores = [23, 45, 56, 78]
axs[0, 1].bar(categorias, valores, color='orange', edgecolor='black')
axs[0, 1].set_title('Ventas por Categoría')
axs[0, 1].grid(axis='y', alpha=0.3)

# Subplot 3: Dispersión
x = np.random.randn(50)
y = np.random.randn(50)
axs[1, 0].scatter(x, y, alpha=0.6, color='green', s=100)
axs[1, 0].set_title('Datos Aleatorios')
axs[1, 0].grid(True, alpha=0.3)

# Subplot 4: Histograma
datos = np.random.randn(500)
axs[1, 1].hist(datos, bins=20, color='purple', alpha=0.7, edgecolor='black')
axs[1, 1].set_title('Distribución')
axs[1, 1].grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('python-curso/05-ciencias-datos/matplotlib/08_subplots.png')
plt.close()
print("Gráfico guardado: 08_subplots.png")

# ========================================
# BOXPLOT (DIAGRAMA DE CAJA)
# ========================================

print("\n=== BOXPLOT ===")

# Datos de diferentes grupos
grupo1 = np.random.normal(100, 10, 200)
grupo2 = np.random.normal(90, 20, 200)
grupo3 = np.random.normal(80, 15, 200)

plt.figure(figsize=(10, 6))
plt.boxplot([grupo1, grupo2, grupo3], labels=['Grupo A', 'Grupo B', 'Grupo C'])
plt.title('Comparación de Grupos', fontsize=14, fontweight='bold')
plt.ylabel('Valores')
plt.grid(axis='y', alpha=0.3)
plt.savefig('python-curso/05-ciencias-datos/matplotlib/09_boxplot.png')
plt.close()
print("Gráfico guardado: 09_boxplot.png")

# ========================================
# HEATMAP (MAPA DE CALOR)
# ========================================

print("\n=== HEATMAP ===")

# Matriz de correlación simulada
data = np.random.rand(10, 10)

plt.figure(figsize=(10, 8))
plt.imshow(data, cmap='YlOrRd', interpolation='nearest')
plt.colorbar(label='Intensidad')
plt.title('Mapa de Calor', fontsize=14, fontweight='bold')
plt.xlabel('Columna')
plt.ylabel('Fila')
plt.savefig('python-curso/05-ciencias-datos/matplotlib/10_heatmap.png')
plt.close()
print("Gráfico guardado: 10_heatmap.png")

# ========================================
# INTEGRACIÓN CON PANDAS
# ========================================

print("\n=== INTEGRACIÓN CON PANDAS ===")

# Crear DataFrame
df = pd.DataFrame({
    'mes': ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun'],
    'ventas': [1200, 1500, 1300, 1800, 2100, 1900],
    'gastos': [800, 900, 850, 1000, 1100, 950]
})

# Gráfico desde DataFrame
plt.figure(figsize=(12, 6))
plt.plot(df['mes'], df['ventas'], marker='o', linewidth=2, label='Ventas')
plt.plot(df['mes'], df['gastos'], marker='s', linewidth=2, label='Gastos')
plt.fill_between(range(len(df)), df['ventas'], df['gastos'], alpha=0.2)

plt.title('Ventas vs Gastos Mensuales', fontsize=14, fontweight='bold')
plt.xlabel('Mes')
plt.ylabel('Monto ($)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('python-curso/05-ciencias-datos/matplotlib/11_pandas.png')
plt.close()
print("Gráfico guardado: 11_pandas.png")

# ========================================
# EJERCICIOS PRÁCTICOS
# ========================================

print("\n=== EJERCICIOS ===")

# 1. Gráfico de tendencia de temperaturas
dias = list(range(1, 31))
temperaturas = 20 + 5 * np.sin(np.linspace(0, 2*np.pi, 30)) + np.random.randn(30) * 2

plt.figure(figsize=(12, 6))
plt.plot(dias, temperaturas, marker='o', linestyle='-', color='orangered', linewidth=2, markersize=6)
plt.title('Temperatura Diaria del Mes', fontsize=14, fontweight='bold')
plt.xlabel('Día del Mes')
plt.ylabel('Temperatura (°C)')
plt.grid(True, alpha=0.3)
plt.axhline(y=temperaturas.mean(), color='blue', linestyle='--',
            label=f'Media: {temperaturas.mean():.1f}°C')
plt.legend()
plt.savefig('python-curso/05-ciencias-datos/matplotlib/ejercicio_1.png')
plt.close()
print("\n1. Gráfico de temperaturas guardado: ejercicio_1.png")

# 2. Comparación de productos
productos = ['Laptop', 'Tablet', 'Smartphone', 'Desktop', 'Smartwatch']
q1 = [45, 30, 85, 25, 40]
q2 = [50, 35, 90, 20, 45]

x = np.arange(len(productos))
ancho = 0.35

plt.figure(figsize=(12, 6))
plt.bar(x - ancho/2, q1, ancho, label='Q1', color='steelblue', edgecolor='black')
plt.bar(x + ancho/2, q2, ancho, label='Q2', color='coral', edgecolor='black')

plt.xlabel('Productos')
plt.ylabel('Ventas (unidades)')
plt.title('Ventas por Trimestre', fontsize=14, fontweight='bold')
plt.xticks(x, productos)
plt.legend()
plt.grid(axis='y', alpha=0.3)
plt.savefig('python-curso/05-ciencias-datos/matplotlib/ejercicio_2.png')
plt.close()
print("2. Gráfico de ventas guardado: ejercicio_2.png")

print("\n=== ¡Todos los gráficos han sido creados! ===")
print("Explora los archivos PNG generados en la carpeta matplotlib/")
print("\n=== ¡Domina Matplotlib para visualización de datos! ===")
