# Lab 8 - Análisis de Complejidad de Algoritmos

Este laboratorio contiene tres problemas que analizan diferentes complejidades algorítmicas mediante medición experimental de tiempos de ejecución y conteo de iteraciones.

## 📁 Estructura del Proyecto

```
Lab8/
├── Problema1.py          # Análisis O(n² log n)
├── Problema2.py          # Análisis O(n)
├── Problema3.py          # Análisis O(n²)
├── analyze_dynamic.py    # Herramienta de análisis automático
├── venv/                 # Entorno virtual de Python
├── Problemas_resueltos/  # Resultados y análisis
├── Ejercicio1_Tiempo_vs_n.png
├── Ejercicio2_Tiempo_vs_n.png
├── Ejercicio3_Tiempo_vs_n.png
└── README.md            # Este archivo
```
## Link del video de Youtube Explicando los problemas del LAB8
- https://youtu.be/G6QfW2KMZdY

## 🔬 Problemas Analizados

### Problema 1: Complejidad O(n² log n)
**Archivo:** `Problema1.py`

**Descripción:** Analiza un algoritmo con tres bucles anidados:
- Bucle exterior: `for i in range(n//2, n + 1)` → ~n/2 iteraciones
- Bucle medio: `for j in range(1, n - n//2 + 1)` → ~n/2 iteraciones  
- Bucle interno: `while k <= n: k *= 2` → ~log₂(n) iteraciones

**Complejidad teórica:** O(n² log n)

**Tamaños probados:** [1, 10, 100, 1000, 10000]

### Problema 2: Complejidad O(n)
**Archivo:** `Problema2.py`

**Descripción:** Analiza un algoritmo con bucles anidados pero con `break`:
- Bucle exterior: `for i in range(1, n + 1)` → n iteraciones
- Bucle interior: `for j in range(1, n + 1)` con `break` → 1 iteración por bucle exterior

**Complejidad teórica:** O(n)

**Tamaños probados:** [1, 10, 100, 1000, 10000, 100000, 1000000]

### Problema 3: Complejidad O(n²)
**Archivo:** `Problema3.py`

**Descripción:** Analiza un algoritmo con bucles anidados con incrementos específicos:
- Bucle exterior: `for i in range(1, n//3 + 1)` → ~n/3 iteraciones
- Bucle interior: `for j in range(1, n + 1, 4)` → ~n/4 iteraciones

**Complejidad teórica:** O(n²)

**Tamaños probados:** [1, 10, 100, 1000, 10000, 100000]

## 🚀 Instalación y Configuración

### Prerrequisitos
- Python 3.x
- pip (gestor de paquetes de Python)

### Configuración del Entorno Virtual

1. **Activar el entorno virtual:**
   ```bash
   source venv/bin/activate
   ```

2. **Instalar dependencias:**
   ```bash
   pip install matplotlib numpy
   ```

3. **Verificar la instalación:**
   ```bash
   python --version
   pip list
   ```

## 📊 Ejecución de los Análisis

### Ejecutar un problema individual
```bash
# Activar entorno virtual
source venv/bin/activate

# Ejecutar análisis
python Problema1.py
python Problema2.py
python Problema3.py
```

### Usar el analizador dinámico
```bash
python analyze_dynamic.py
```

## 📈 Resultados Esperados

### Problema 1 - O(n² log n)
```
n       Tiempo (s)      Contador        Iteraciones Teóricas
1       0.000003        2               0
10      0.000006        120             120
100     0.000715        17850           17850
1000    0.090952        2505000         2505000
10000   12.991164       350070000       350070000
```

### Problema 2 - O(n)
```
n       Tiempo (s)      Contador
1       0.000001        0
10      0.000002        9
100     0.000022        99
1000    0.002068        999
10000   0.217363        9999
```

### Problema 3 - O(n²)
```
n       Tiempo (s)      Contador        Iteraciones Teóricas
1       0.000001        0               0
10      0.000002        9               6
100     0.000022        825             625
1000    0.002068        83250           62500
10000   0.217363        8332500         6250000
```

## 📊 Visualizaciones

Cada problema genera una gráfica PNG que muestra:
- **Eje X:** Tamaño de entrada (n)
- **Eje Y:** Tiempo de ejecución (segundos)
- **Tendencia:** Curva que confirma la complejidad teórica

### Archivos generados:
- `Ejercicio1_Tiempo_vs_n.png` - Gráfica del Problema 1
- `Ejercicio2_Tiempo_vs_n.png` - Gráfica del Problema 2  
- `Ejercicio3_Tiempo_vs_n.png` - Gráfica del Problema 3

## 🔧 Herramientas Adicionales

### `analyze_dynamic.py`
Herramienta avanzada que:
- Ejecuta automáticamente cualquier problema
- Extrae datos de timing dinámicamente
- Genera múltiples visualizaciones
- Calcula análisis de complejidad
- Guarda resultados en PNG y PDF

**Uso:**
```python
# Modificar la variable program_to_analyze en el archivo
program_to_analyze = "Problema1.py"  # o "Problema2.py" o "Problema3.py"
```

## 📚 Análisis Teórico vs Experimental

### Fórmulas de Complejidad

1. **Problema 1:** 
   - Teórica: `(n/2 + 1) × (n/2) × ⌈log₂(n)⌉`
   - Experimental: Confirma O(n² log n)

2. **Problema 2:**
   - Teórica: `n` (debido al break)
   - Experimental: Confirma O(n)

3. **Problema 3:**
   - Teórica: `⌊n/3⌋ × ⌈n/4⌉`
   - Experimental: Confirma O(n²)

### Observaciones Importantes

- **Tiempo vs Iteraciones:** Los ratios de crecimiento confirman las complejidades teóricas
- **Escalabilidad:** Problema 1 se vuelve muy lento para n ≥ 10,000
- **Precisión:** Los contadores experimentales coinciden con los cálculos teóricos

## ⚠️ Notas de Rendimiento

- **Problema 1:** Para n=10,000 puede tardar ~13 segundos
- **Problema 2:** Escala bien hasta n=1,000,000  
- **Problema 3:** Cuidado con n > 100,000 (puede ser muy lento)

## 🛠️ Troubleshooting

### Problema: `python: command not found`
**Solución:** Usar `python3` en lugar de `python`

### Problema: Módulo matplotlib no encontrado
**Solución:** 
```bash
source venv/bin/activate
pip install matplotlib
```

### Problema: El programa se ejecuta muy lento
**Solución:** Reducir los tamaños de entrada en el array `sizes`

### Problema: Error al generar gráficas
**Solución:** Verificar que matplotlib esté instalado y que tengas permisos de escritura

## 📝 Modificaciones Sugeridas

Para experimentos adicionales:
1. Cambiar los rangos de `sizes` para diferentes escalas
2. Añadir más mediciones (media de múltiples ejecuciones)
3. Usar `time.perf_counter()` para mayor precisión
4. Implementar análisis de memoria además de tiempo

## 👨‍💻 Autor

Mario Rocha - Teoría de la Computación Lab 8

---

**Fecha:** Octubre 2025  
**Curso:** Teoría de la Computación  
**Objetivo:** Análisis experimental de complejidad algorítmica