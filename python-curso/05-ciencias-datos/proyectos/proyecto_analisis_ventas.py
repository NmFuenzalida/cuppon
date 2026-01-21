"""
PROYECTO PRÁCTICO - ANÁLISIS DE VENTAS
=======================================

Proyecto completo que integra NumPy, Pandas y Matplotlib para
analizar datos de ventas de una tienda online.

Este proyecto demuestra:
- Creación y manipulación de datos con Pandas
- Cálculos estadísticos con NumPy
- Visualizaciones con Matplotlib
- Análisis exploratorio de datos (EDA)
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

print("="*60)
print("  PROYECTO: ANÁLISIS DE VENTAS DE TIENDA ONLINE")
print("="*60)

# ========================================
# 1. GENERACIÓN DE DATOS SIMULADOS
# ========================================

print("\n1️⃣  GENERANDO DATOS DE VENTAS...")

# Configurar semilla para reproducibilidad
np.random.seed(42)

# Generar fechas (últimos 6 meses)
fecha_inicio = datetime(2024, 1, 1)
fechas = [fecha_inicio + timedelta(days=i) for i in range(180)]

# Productos
productos = ['Laptop', 'Tablet', 'Smartphone', 'Auriculares', 'Mouse', 'Teclado']
categorias = ['Computadoras', 'Computadoras', 'Móviles', 'Accesorios', 'Accesorios', 'Accesorios']
precios_base = [800, 400, 600, 50, 20, 40]

# Generar 1000 transacciones
n_transacciones = 1000

datos_ventas = {
    'fecha': np.random.choice(fechas, n_transacciones),
    'producto': np.random.choice(productos, n_transacciones),
    'cantidad': np.random.randint(1, 5, n_transacciones),
    'descuento': np.random.choice([0, 5, 10, 15, 20], n_transacciones),
}

# Crear DataFrame
df = pd.DataFrame(datos_ventas)

# Agregar categoría y precio
df['categoria'] = df['producto'].map(dict(zip(productos, categorias)))
df['precio_unitario'] = df['producto'].map(dict(zip(productos, precios_base)))

# Calcular totales
df['subtotal'] = df['precio_unitario'] * df['cantidad']
df['monto_descuento'] = df['subtotal'] * (df['descuento'] / 100)
df['total'] = df['subtotal'] - df['monto_descuento']

# Agregar información temporal
df['mes'] = df['fecha'].dt.month_name()
df['dia_semana'] = df['fecha'].dt.day_name()

print(f"✓ {len(df)} transacciones generadas")
print(f"\nPrimeras 5 transacciones:")
print(df.head())

# ========================================
# 2. ESTADÍSTICAS GENERALES
# ========================================

print("\n2️⃣  ESTADÍSTICAS GENERALES")
print("-" * 60)

print(f"Período analizado: {df['fecha'].min().date()} a {df['fecha'].max().date()}")
print(f"Total de transacciones: {len(df)}")
print(f"Productos vendidos: {df['cantidad'].sum()} unidades")
print(f"Ingresos totales: ${df['total'].sum():,.2f}")
print(f"Ticket promedio: ${df['total'].mean():.2f}")
print(f"Venta mínima: ${df['total'].min():.2f}")
print(f"Venta máxima: ${df['total'].max():.2f}")
print(f"Descuento promedio: {df['descuento'].mean():.1f}%")

# ========================================
# 3. ANÁLISIS POR PRODUCTO
# ========================================

print("\n3️⃣  ANÁLISIS POR PRODUCTO")
print("-" * 60)

ventas_producto = df.groupby('producto').agg({
    'cantidad': 'sum',
    'total': ['sum', 'mean', 'count']
}).round(2)

ventas_producto.columns = ['Unidades', 'Ingresos', 'Ticket Medio', 'Transacciones']
ventas_producto = ventas_producto.sort_values('Ingresos', ascending=False)

print(ventas_producto)

producto_top = ventas_producto.index[0]
print(f"\n🏆 Producto más vendido: {producto_top}")
print(f"   Ingresos: ${ventas_producto.loc[producto_top, 'Ingresos']:,.2f}")

# ========================================
# 4. ANÁLISIS POR CATEGORÍA
# ========================================

print("\n4️⃣  ANÁLISIS POR CATEGORÍA")
print("-" * 60)

ventas_categoria = df.groupby('categoria').agg({
    'total': 'sum',
    'cantidad': 'sum'
}).round(2)

ventas_categoria.columns = ['Ingresos', 'Unidades']
ventas_categoria = ventas_categoria.sort_values('Ingresos', ascending=False)
ventas_categoria['Porcentaje'] = (ventas_categoria['Ingresos'] / ventas_categoria['Ingresos'].sum() * 100).round(1)

print(ventas_categoria)

# ========================================
# 5. ANÁLISIS TEMPORAL
# ========================================

print("\n5️⃣  ANÁLISIS TEMPORAL")
print("-" * 60)

# Ventas por mes
ventas_mes = df.groupby('mes')['total'].sum().round(2)
print("\nIngresos por mes:")
print(ventas_mes)

# Ventas por día de la semana
ventas_dia = df.groupby('dia_semana')['total'].agg(['sum', 'count', 'mean']).round(2)
ventas_dia.columns = ['Ingresos', 'Transacciones', 'Ticket Medio']

# Ordenar días de la semana
dias_orden = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
ventas_dia = ventas_dia.reindex(dias_orden)

print("\nVentas por día de la semana:")
print(ventas_dia)

mejor_dia = ventas_dia['Ingresos'].idxmax()
print(f"\n📅 Mejor día de ventas: {mejor_dia}")

# ========================================
# 6. VISUALIZACIONES
# ========================================

print("\n6️⃣  GENERANDO VISUALIZACIONES...")

# Crear figura con múltiples subplots
fig = plt.figure(figsize=(16, 12))
fig.suptitle('Dashboard de Análisis de Ventas', fontsize=20, fontweight='bold', y=0.995)

# ----- Gráfico 1: Ventas por Producto -----
ax1 = plt.subplot(3, 2, 1)
productos_top = ventas_producto.head(6)
colores = plt.cm.Set3(range(len(productos_top)))
ax1.barh(productos_top.index, productos_top['Ingresos'], color=colores, edgecolor='black')
ax1.set_xlabel('Ingresos ($)', fontweight='bold')
ax1.set_title('Ingresos por Producto', fontsize=12, fontweight='bold')
ax1.grid(axis='x', alpha=0.3)
for i, v in enumerate(productos_top['Ingresos']):
    ax1.text(v + 1000, i, f'${v:,.0f}', va='center', fontweight='bold')

# ----- Gráfico 2: Distribución por Categoría -----
ax2 = plt.subplot(3, 2, 2)
colores_cat = ['#FF6B6B', '#4ECDC4', '#45B7D1']
explode = (0.05, 0.05, 0.05)
ax2.pie(ventas_categoria['Ingresos'], labels=ventas_categoria.index,
        autopct='%1.1f%%', colors=colores_cat, explode=explode,
        shadow=True, startangle=90)
ax2.set_title('Distribución de Ingresos por Categoría', fontsize=12, fontweight='bold')

# ----- Gráfico 3: Tendencia Temporal -----
ax3 = plt.subplot(3, 2, 3)
ventas_diarias = df.groupby('fecha')['total'].sum()
ax3.plot(ventas_diarias.index, ventas_diarias.values, linewidth=2, color='#3498db')
ax3.fill_between(ventas_diarias.index, ventas_diarias.values, alpha=0.3, color='#3498db')
ax3.set_xlabel('Fecha', fontweight='bold')
ax3.set_ylabel('Ingresos ($)', fontweight='bold')
ax3.set_title('Tendencia de Ventas Diarias', fontsize=12, fontweight='bold')
ax3.grid(True, alpha=0.3)
plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45)

# ----- Gráfico 4: Ventas por Día de la Semana -----
ax4 = plt.subplot(3, 2, 4)
dias_esp = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
colores_dias = ['#e74c3c' if i == ventas_dia['Ingresos'].values.argmax() else '#95a5a6'
                for i in range(len(ventas_dia))]
ax4.bar(dias_esp, ventas_dia['Ingresos'], color=colores_dias, edgecolor='black')
ax4.set_ylabel('Ingresos ($)', fontweight='bold')
ax4.set_title('Ingresos por Día de la Semana', fontsize=12, fontweight='bold')
ax4.grid(axis='y', alpha=0.3)
plt.setp(ax4.xaxis.get_majorticklabels(), rotation=45)

# ----- Gráfico 5: Distribución de Descuentos -----
ax5 = plt.subplot(3, 2, 5)
descuentos = df['descuento'].value_counts().sort_index()
ax5.bar(descuentos.index, descuentos.values, color='#f39c12', edgecolor='black', width=3)
ax5.set_xlabel('Descuento (%)', fontweight='bold')
ax5.set_ylabel('Cantidad de Transacciones', fontweight='bold')
ax5.set_title('Distribución de Descuentos Aplicados', fontsize=12, fontweight='bold')
ax5.grid(axis='y', alpha=0.3)

# ----- Gráfico 6: Top Productos por Unidades -----
ax6 = plt.subplot(3, 2, 6)
unidades_producto = df.groupby('producto')['cantidad'].sum().sort_values(ascending=True)
colores_unidades = plt.cm.Spectral(np.linspace(0, 1, len(unidades_producto)))
ax6.barh(unidades_producto.index, unidades_producto.values,
         color=colores_unidades, edgecolor='black')
ax6.set_xlabel('Unidades Vendidas', fontweight='bold')
ax6.set_title('Productos Más Vendidos (Unidades)', fontsize=12, fontweight='bold')
ax6.grid(axis='x', alpha=0.3)
for i, v in enumerate(unidades_producto.values):
    ax6.text(v + 10, i, f'{v}', va='center', fontweight='bold')

plt.tight_layout()
plt.savefig('python-curso/05-ciencias-datos/proyectos/dashboard_ventas.png', dpi=300, bbox_inches='tight')
plt.close()

print("✓ Dashboard guardado: dashboard_ventas.png")

# ========================================
# 7. ANÁLISIS ESTADÍSTICO AVANZADO
# ========================================

print("\n7️⃣  ANÁLISIS ESTADÍSTICO AVANZADO")
print("-" * 60)

# Correlación entre variables
print("\nCorrelación entre variables numéricas:")
correlacion = df[['cantidad', 'precio_unitario', 'descuento', 'total']].corr()
print(correlacion.round(3))

# Percentiles de ventas
print("\nDistribución de ventas (percentiles):")
percentiles = [25, 50, 75, 90, 95, 99]
for p in percentiles:
    valor = np.percentile(df['total'], p)
    print(f"  {p}° percentil: ${valor:.2f}")

# ========================================
# 8. INSIGHTS Y RECOMENDACIONES
# ========================================

print("\n8️⃣  INSIGHTS Y RECOMENDACIONES")
print("=" * 60)

# Calcular métricas clave
ingreso_total = df['total'].sum()
mejor_producto = ventas_producto.index[0]
mejor_categoria = ventas_categoria.index[0]
descuento_promedio = df['descuento'].mean()
transacciones_con_descuento = (df['descuento'] > 0).sum()
porcentaje_descuento = (transacciones_con_descuento / len(df)) * 100

print("\n📊 RESUMEN EJECUTIVO:")
print(f"  • Ingresos totales: ${ingreso_total:,.2f}")
print(f"  • Producto estrella: {mejor_producto}")
print(f"  • Categoría líder: {mejor_categoria} ({ventas_categoria.loc[mejor_categoria, 'Porcentaje']}%)")
print(f"  • Mejor día: {mejor_dia}")
print(f"  • Descuentos: {porcentaje_descuento:.1f}% de transacciones")

print("\n💡 RECOMENDACIONES:")
print(f"  1. Incrementar inventario de '{mejor_producto}' (mayor generador de ingresos)")
print(f"  2. Promocionar más los {mejor_dia}s (día de mejores ventas)")
print(f"  3. Optimizar descuentos (promedio actual: {descuento_promedio:.1f}%)")
print(f"  4. Potenciar categoría '{mejor_categoria}' en marketing")

# ========================================
# 9. EXPORTAR RESULTADOS
# ========================================

print("\n9️⃣  EXPORTANDO RESULTADOS...")

# Guardar datos procesados
df.to_csv('python-curso/05-ciencias-datos/proyectos/ventas_completo.csv', index=False)
print("✓ Datos completos: ventas_completo.csv")

# Guardar resumen
resumen = pd.DataFrame({
    'Métrica': [
        'Total Transacciones',
        'Ingresos Totales',
        'Ticket Promedio',
        'Producto Top',
        'Categoría Top',
        'Mejor Día'
    ],
    'Valor': [
        len(df),
        f"${ingreso_total:,.2f}",
        f"${df['total'].mean():.2f}",
        mejor_producto,
        mejor_categoria,
        mejor_dia
    ]
})
resumen.to_csv('python-curso/05-ciencias-datos/proyectos/resumen_ejecutivo.csv', index=False)
print("✓ Resumen ejecutivo: resumen_ejecutivo.csv")

print("\n" + "=" * 60)
print("  ✅ ANÁLISIS COMPLETADO EXITOSAMENTE")
print("=" * 60)
print("\n📁 Archivos generados:")
print("  • dashboard_ventas.png - Visualizaciones completas")
print("  • ventas_completo.csv - Dataset procesado")
print("  • resumen_ejecutivo.csv - Resumen de métricas clave")
print("\n🎉 ¡Proyecto completado! Revisa los archivos generados.")
