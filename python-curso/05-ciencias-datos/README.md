# 📊 Python para Ciencias de Datos

Esta sección te enseñará las herramientas esenciales para análisis de datos en Python.

## 🎯 Objetivos de Aprendizaje

Al completar esta sección, serás capaz de:

- ✅ Manipular arrays numéricos eficientemente con **NumPy**
- ✅ Analizar y procesar datos tabulares con **Pandas**
- ✅ Crear visualizaciones profesionales con **Matplotlib**
- ✅ Realizar análisis exploratorio de datos (EDA)
- ✅ Construir proyectos completos de ciencia de datos

## 📚 Contenido

### 1. NumPy - Computación Numérica
📁 **Carpeta:** `numpy/`

NumPy es la base de la computación científica en Python. Proporciona:
- Arrays multidimensionales de alto rendimiento
- Operaciones matemáticas vectorizadas
- Funciones estadísticas y álgebra lineal
- Generación de números aleatorios

**Archivos:**
- `01_introduccion_numpy.py` - Fundamentos completos de NumPy

**Temas cubiertos:**
- Creación de arrays (zeros, ones, arange, linspace)
- Indexación y slicing
- Operaciones aritméticas y broadcasting
- Funciones matemáticas y estadísticas
- Reshape y transpose
- Álgebra lineal básica

### 2. Pandas - Análisis de Datos
📁 **Carpeta:** `pandas/`

Pandas es la herramienta principal para análisis de datos en Python:
- DataFrames para datos tabulares
- Manipulación y limpieza de datos
- Agrupación y agregación
- Manejo de datos faltantes

**Archivos:**
- `01_introduccion_pandas.py` - Fundamentos completos de Pandas

**Temas cubiertos:**
- Series y DataFrames
- Selección y filtrado de datos
- Agregar, modificar y eliminar datos
- Ordenar y buscar
- Manejo de valores faltantes (NaN)
- Agrupación (groupby) y agregación
- Merge y join de DataFrames
- Lectura/escritura de archivos (CSV, Excel, JSON)

### 3. Matplotlib - Visualización de Datos
📁 **Carpeta:** `matplotlib/`

Matplotlib permite crear visualizaciones estáticas, animadas e interactivas:
- Gráficos de líneas, barras, dispersión
- Histogramas y boxplots
- Gráficos circulares (pie charts)
- Mapas de calor (heatmaps)
- Subplots y dashboards

**Archivos:**
- `01_introduccion_matplotlib.py` - Fundamentos completos de Matplotlib

**Temas cubiertos:**
- Gráficos de líneas y personalización
- Scatter plots (dispersión)
- Gráficos de barras (verticales y horizontales)
- Histogramas
- Gráficos circulares
- Subplots y múltiples gráficos
- Boxplots y heatmaps
- Integración con Pandas

### 4. Proyectos Prácticos
📁 **Carpeta:** `proyectos/`

Proyectos completos que integran NumPy, Pandas y Matplotlib:

**Proyectos disponibles:**
- `proyecto_analisis_ventas.py` - Análisis completo de datos de ventas
  - Generación de datos simulados
  - Análisis estadístico
  - Visualizaciones (dashboard completo)
  - Exportación de resultados

## 🚀 Instalación de Librerías

Antes de comenzar, instala las bibliotecas necesarias:

```bash
# Instalación individual
pip install numpy
pip install pandas
pip install matplotlib

# O instalar todas a la vez
pip install numpy pandas matplotlib

# Para un entorno completo de ciencia de datos
pip install numpy pandas matplotlib jupyter seaborn scikit-learn
```

## 📖 Orden de Aprendizaje Recomendado

1. **NumPy** (2-3 días)
   - Ejecuta y estudia `numpy/01_introduccion_numpy.py`
   - Practica creando tus propios arrays
   - Experimenta con operaciones matemáticas

2. **Pandas** (3-4 días)
   - Ejecuta y estudia `pandas/01_introduccion_pandas.py`
   - Crea tus propios DataFrames
   - Practica con datos reales (CSV de internet)

3. **Matplotlib** (2-3 días)
   - Ejecuta y estudia `matplotlib/01_introduccion_matplotlib.py`
   - Crea tus propias visualizaciones
   - Experimenta con estilos y colores

4. **Proyectos** (1-2 semanas)
   - Ejecuta `proyectos/proyecto_analisis_ventas.py`
   - Analiza el código y entiende cada sección
   - Crea tu propio proyecto con datos diferentes

## 💡 Consejos de Aprendizaje

### Para NumPy:
- Piensa en vectorización en lugar de bucles
- Usa broadcasting para operaciones eficientes
- Practica con arrays 2D (matrices)

### Para Pandas:
- Familiarízate con loc e iloc para selección
- Domina groupby para agregaciones
- Aprende a limpiar datos faltantes

### Para Matplotlib:
- Comienza con gráficos simples
- Personaliza gradualmente (títulos, etiquetas, colores)
- Usa subplots para múltiples visualizaciones

## 🎓 Recursos Adicionales

### Documentación Oficial:
- [NumPy](https://numpy.org/doc/stable/) - Documentación completa
- [Pandas](https://pandas.pydata.org/docs/) - Guías y tutoriales
- [Matplotlib](https://matplotlib.org/stable/contents.html) - Galería de ejemplos

### Datasets para Practicar:
- [Kaggle](https://www.kaggle.com/datasets) - Miles de datasets
- [UCI Machine Learning](https://archive.ics.uci.edu/ml/index.php) - Datasets clásicos
- [Data.gov](https://www.data.gov/) - Datos gubernamentales

### Tutoriales Interactivos:
- [Google Colab](https://colab.research.google.com/) - Jupyter notebooks en la nube
- [Kaggle Learn](https://www.kaggle.com/learn) - Cursos interactivos

## 🔧 Ejercicios Sugeridos

### Nivel Principiante:
1. Crear un array de 100 números aleatorios y calcular estadísticas
2. Cargar un CSV y mostrar las primeras 10 filas
3. Crear un gráfico de barras con tus películas favoritas

### Nivel Intermedio:
4. Analizar datos de ventas y encontrar tendencias
5. Crear un dashboard con 4 gráficos diferentes
6. Limpiar un dataset con valores faltantes

### Nivel Avanzado:
7. Analizar correlaciones entre variables
8. Crear visualizaciones interactivas
9. Construir un pipeline completo de análisis de datos

## 🏆 Proyecto Final Sugerido

Crea tu propio análisis de datos:

1. **Elige un tema** (deportes, finanzas, clima, etc.)
2. **Obtén datos** (Kaggle, API, web scraping)
3. **Limpia y procesa** (Pandas)
4. **Analiza** (NumPy, estadísticas)
5. **Visualiza** (Matplotlib, dashboard)
6. **Presenta** (conclusiones y recomendaciones)

## 🎯 Próximos Pasos

Después de dominar estas herramientas:

1. **Seaborn** - Visualizaciones estadísticas avanzadas
2. **Plotly** - Gráficos interactivos
3. **Scikit-learn** - Machine Learning
4. **Jupyter Notebooks** - Entorno interactivo
5. **SQL con Pandas** - Integración con bases de datos

---

¡Feliz aprendizaje! 🚀 Recuerda: la práctica constante es clave para dominar la ciencia de datos.
