"""
CIENCIAS DE DATOS - INTRODUCCIÓN A PANDAS
==========================================

Pandas es la biblioteca principal para análisis y manipulación de datos en Python.
Proporciona estructuras de datos potentes y herramientas de análisis.

Instalación: pip install pandas
"""

import pandas as pd
import numpy as np

# ========================================
# SERIES - ARRAY UNIDIMENSIONAL CON ETIQUETAS
# ========================================

print("=== SERIES ===")

# Crear Series desde lista
serie1 = pd.Series([10, 20, 30, 40, 50])
print("Serie básica:")
print(serie1)

# Serie con índices personalizados
serie2 = pd.Series([100, 200, 300], index=['a', 'b', 'c'])
print("\nSerie con índices:")
print(serie2)

# Serie desde diccionario
datos_dict = {'Madrid': 3200000, 'Barcelona': 1600000, 'Valencia': 800000}
poblacion = pd.Series(datos_dict)
print("\nSerie desde diccionario:")
print(poblacion)

# Acceso a elementos
print(f"\nPoblación de Madrid: {poblacion['Madrid']}")
print(f"Ciudades con más de 1M: {poblacion[poblacion > 1000000]}")

# ========================================
# DATAFRAME - TABLA DE DATOS
# ========================================

print("\n=== DATAFRAME ===")

# Crear DataFrame desde diccionario
datos = {
    'nombre': ['Ana', 'Carlos', 'Elena', 'David'],
    'edad': [25, 30, 28, 35],
    'ciudad': ['Madrid', 'Barcelona', 'Valencia', 'Sevilla'],
    'salario': [30000, 45000, 38000, 42000]
}
df = pd.DataFrame(datos)
print("DataFrame básico:")
print(df)

# Información del DataFrame
print(f"\nForma (shape): {df.shape}")
print(f"Columnas: {df.columns.tolist()}")
print(f"Tipos de datos:\n{df.dtypes}")

# ========================================
# INSPECCIÓN DE DATOS
# ========================================

print("\n=== INSPECCIÓN DE DATOS ===")

# Ver primeras filas
print("Primeras 2 filas:")
print(df.head(2))

# Ver últimas filas
print("\nÚltimas 2 filas:")
print(df.tail(2))

# Información general
print("\nInformación del DataFrame:")
print(df.info())

# Estadísticas descriptivas
print("\nEstadísticas:")
print(df.describe())

# ========================================
# SELECCIÓN DE DATOS
# ========================================

print("\n=== SELECCIÓN DE DATOS ===")

# Seleccionar columna
print("Columna 'nombre':")
print(df['nombre'])

# Seleccionar múltiples columnas
print("\nNombre y edad:")
print(df[['nombre', 'edad']])

# Seleccionar filas por índice (iloc)
print("\nPrimera fila (iloc):")
print(df.iloc[0])

# Seleccionar por etiqueta (loc)
print("\nFila 0 con loc:")
print(df.loc[0])

# Seleccionar rango
print("\nFilas 1 a 2:")
print(df.iloc[1:3])

# Seleccionar con condición
print("\nPersonas mayores de 28:")
print(df[df['edad'] > 28])

# Múltiples condiciones
print("\nMayores de 25 en Madrid o Barcelona:")
print(df[(df['edad'] > 25) & (df['ciudad'].isin(['Madrid', 'Barcelona']))])

# ========================================
# AGREGAR Y MODIFICAR DATOS
# ========================================

print("\n=== AGREGAR Y MODIFICAR ===")

# Crear copia para no modificar el original
df_copia = df.copy()

# Agregar nueva columna
df_copia['experiencia'] = [2, 8, 4, 10]
print("Con columna 'experiencia':")
print(df_copia)

# Calcular columna basada en otras
df_copia['salario_mensual'] = df_copia['salario'] / 12
print("\nCon salario mensual:")
print(df_copia[['nombre', 'salario', 'salario_mensual']])

# Modificar valores
df_copia.loc[0, 'edad'] = 26
print("\nEdad de Ana modificada:")
print(df_copia.head(1))

# Agregar nueva fila
nueva_persona = pd.DataFrame({
    'nombre': ['Laura'],
    'edad': [27],
    'ciudad': ['Bilbao'],
    'salario': [35000],
    'experiencia': [3],
    'salario_mensual': [35000/12]
})
df_copia = pd.concat([df_copia, nueva_persona], ignore_index=True)
print("\nCon nueva persona:")
print(df_copia)

# ========================================
# ORDENAR DATOS
# ========================================

print("\n=== ORDENAR DATOS ===")

# Ordenar por columna
print("Ordenado por edad:")
print(df.sort_values('edad'))

# Ordenar descendente
print("\nOrdenado por salario (descendente):")
print(df.sort_values('salario', ascending=False))

# Ordenar por múltiples columnas
print("\nOrdenado por edad y nombre:")
print(df.sort_values(['edad', 'nombre']))

# ========================================
# FILTRAR Y BUSCAR
# ========================================

print("\n=== FILTRAR Y BUSCAR ===")

# Filtros simples
madrid = df[df['ciudad'] == 'Madrid']
print("Personas en Madrid:")
print(madrid)

# Buscar valores únicos
print("\nCiudades únicas:")
print(df['ciudad'].unique())

# Contar valores
print("\nConteo de ciudades:")
print(df['ciudad'].value_counts())

# ========================================
# MANEJO DE DATOS FALTANTES
# ========================================

print("\n=== DATOS FALTANTES ===")

# Crear DataFrame con valores faltantes
df_faltantes = pd.DataFrame({
    'A': [1, 2, np.nan, 4],
    'B': [5, np.nan, np.nan, 8],
    'C': [9, 10, 11, 12]
})
print("DataFrame con NaN:")
print(df_faltantes)

# Detectar NaN
print("\nValores nulos:")
print(df_faltantes.isnull())

# Contar NaN por columna
print("\nCantidad de NaN por columna:")
print(df_faltantes.isnull().sum())

# Eliminar filas con NaN
print("\nSin filas con NaN:")
print(df_faltantes.dropna())

# Rellenar NaN
print("\nNaN rellenados con 0:")
print(df_faltantes.fillna(0))

# Rellenar con media
print("\nNaN rellenados con media de columna:")
print(df_faltantes.fillna(df_faltantes.mean()))

# ========================================
# AGRUPACIÓN Y AGREGACIÓN
# ========================================

print("\n=== AGRUPACIÓN ===")

# Crear DataFrame de ventas
ventas = pd.DataFrame({
    'producto': ['A', 'B', 'A', 'B', 'A', 'C'],
    'region': ['Norte', 'Norte', 'Sur', 'Sur', 'Norte', 'Sur'],
    'cantidad': [10, 15, 12, 8, 20, 14],
    'precio': [100, 150, 100, 150, 100, 200]
})
print("Ventas:")
print(ventas)

# Agrupar y sumar
print("\nVentas por producto:")
print(ventas.groupby('producto')['cantidad'].sum())

# Múltiples agregaciones
print("\nEstadísticas por región:")
print(ventas.groupby('region')['cantidad'].agg(['sum', 'mean', 'count']))

# Agrupar por múltiples columnas
print("\nVentas por producto y región:")
print(ventas.groupby(['producto', 'region'])['cantidad'].sum())

# ========================================
# MERGE Y JOIN
# ========================================

print("\n=== MERGE Y JOIN ===")

# Crear dos DataFrames
clientes = pd.DataFrame({
    'id': [1, 2, 3],
    'nombre': ['Ana', 'Carlos', 'Elena']
})

compras = pd.DataFrame({
    'id': [1, 1, 2, 3],
    'producto': ['Libro', 'Laptop', 'Mouse', 'Teclado'],
    'monto': [15, 800, 25, 60]
})

print("Clientes:")
print(clientes)
print("\nCompras:")
print(compras)

# Merge (unir por columna común)
resultado = pd.merge(clientes, compras, on='id')
print("\nMerge de clientes y compras:")
print(resultado)

# ========================================
# LECTURA Y ESCRITURA DE ARCHIVOS
# ========================================

print("\n=== LECTURA Y ESCRITURA ===")

# Crear archivo CSV
df.to_csv('empleados.csv', index=False)
print("Archivo 'empleados.csv' creado")

# Leer CSV
df_leido = pd.read_csv('empleados.csv')
print("\nArchivo CSV leído:")
print(df_leido)

# También soporta Excel, JSON, SQL, etc.
# df.to_excel('empleados.xlsx')
# df.to_json('empleados.json')

# ========================================
# EJERCICIOS PRÁCTICOS
# ========================================

print("\n=== EJERCICIOS ===")

# 1. Análisis de estudiantes
estudiantes = pd.DataFrame({
    'nombre': ['Ana', 'Carlos', 'Elena', 'David', 'Laura'],
    'matematicas': [85, 72, 90, 68, 95],
    'ciencias': [78, 88, 85, 65, 92],
    'historia': [92, 75, 88, 70, 85]
})

estudiantes['promedio'] = estudiantes[['matematicas', 'ciencias', 'historia']].mean(axis=1)
print("\n1. Estudiantes con promedio:")
print(estudiantes)
print(f"\nMejor promedio: {estudiantes.loc[estudiantes['promedio'].idxmax(), 'nombre']}")

# 2. Filtrar y contar
mayores_80 = estudiantes[estudiantes['promedio'] > 80]
print(f"\n2. Estudiantes con promedio >80: {len(mayores_80)}")

# 3. Crear pivot table
ventas_dia = pd.DataFrame({
    'dia': ['Lun', 'Lun', 'Mar', 'Mar', 'Mie'],
    'producto': ['A', 'B', 'A', 'B', 'A'],
    'ventas': [100, 150, 120, 130, 110]
})
pivot = ventas_dia.pivot_table(values='ventas', index='dia', columns='producto', aggfunc='sum')
print("\n3. Pivot table de ventas:")
print(pivot)

print("\n=== ¡Domina Pandas para análisis de datos! ===")

# Limpiar archivo temporal
import os
if os.path.exists('empleados.csv'):
    os.remove('empleados.csv')
