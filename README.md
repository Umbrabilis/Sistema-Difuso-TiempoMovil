# Sistema de Lógica Difusa — Evaluador de Uso Problemático de Apps Móviles

Sistema inteligente basado en lógica difusa que evalúa el nivel de uso problemático de aplicaciones móviles mediante tres variables de entrada, proporcionando un diagnóstico en una escala de 0 a 100.

---

## Descripción

Este proyecto implementa un sistema de control difuso usando la librería `scikit-fuzzy` de Python. El sistema analiza patrones de uso de aplicaciones móviles y clasifica el nivel de uso problemático en cuatro categorías: Saludable, Moderado, Problemático y Adictivo.

La lógica difusa es adecuada para este problema porque captura la incertidumbre inherente al comportamiento humano, permite definir reglas lingüísticas intuitivas y transita suavemente entre categorías, simulando el razonamiento aproximado de un experto.

---

## Variables del Sistema

### Entradas

| Variable | Rango | Unidad | Descripción |
|----------|-------|--------|-------------|
| Horas de Uso | 0 - 24 | horas | Tiempo diario de uso de la aplicación |
| Frecuencia de Apertura | 0 - 100 | veces | Número de aperturas de la app por día |
| Uso Nocturno | 0 - 7 | horas | Horas de uso entre las 11pm y 6am |

### Salida

| Variable | Rango | Descripción |
|----------|-------|-------------|
| Nivel de Uso | 0 - 100 | Clasificación del uso problemático |

---

## Conjuntos Difusos

### Horas de Uso Diario
```
Bajo      [0,  0,  1,  3]
Moderado  [1,  3,  4,  6]
Alto      [4,  6,  8,  11]
Excesivo  [9,  13, 24, 24]
```

### Frecuencia de Apertura
```
Baja      [0,  0,  5,  12]
Media     [8,  15, 20, 28]
Alta      [22, 32, 42, 55]
Muy Alta  [45, 60, 100, 100]
```

### Uso Nocturno
```
Ninguno   [0,   0,   0.3, 0.8]
Leve      [0.5, 1,   1.5, 2.5]
Moderado  [1.8, 2.5, 3.5, 4.5]
Severo    [3.5, 5,   7,   7]
```

### Nivel de Uso — Salida
```
Saludable     [0,  0,  15, 25]
Moderado      [15, 25, 40, 50]
Problemático  [40, 55, 68, 78]
Adictivo      [68, 80, 100, 100]
```

Todos los conjuntos fueron definidos con funciones de membresía trapezoidales (`trapmf`).

---

## Reglas Difusos

El sistema contiene 22 reglas organizadas en cuatro grupos:

### Saludable
1. Si (horas BAJO) Y (frecuencia BAJA) Y (nocturno NINGUNO) → SALUDABLE
2. Si (horas BAJO) Y (frecuencia BAJA) Y (nocturno LEVE) → SALUDABLE
3. Si (horas MODERADO) Y (frecuencia BAJA) Y (nocturno NINGUNO) → SALUDABLE

### Moderado
4. Si (horas MODERADO) Y (frecuencia MEDIA) Y (nocturno NINGUNO) → MODERADO
5. Si (horas MODERADO) Y (frecuencia MEDIA) Y (nocturno LEVE) → MODERADO
6. Si (horas BAJO) Y (frecuencia MEDIA) Y (nocturno LEVE) → MODERADO
7. Si (horas ALTO) Y (frecuencia BAJA) Y (nocturno NINGUNO) → MODERADO
8. Si (horas ALTO) Y (frecuencia BAJA) Y (nocturno LEVE) → MODERADO

### Problemático
9.  Si (horas ALTO) Y (frecuencia MEDIA) Y (nocturno MODERADO) → PROBLEMATICO
10. Si (horas ALTO) Y (frecuencia ALTA) Y (nocturno LEVE) → PROBLEMATICO
11. Si (horas ALTO) Y (frecuencia ALTA) Y (nocturno MODERADO) → PROBLEMATICO
12. Si (horas MODERADO) Y (frecuencia MUY_ALTA) Y (nocturno MODERADO) → PROBLEMATICO
13. Si (horas EXCESIVO) Y (frecuencia MEDIA) Y (nocturno LEVE) → PROBLEMATICO
14. Si (horas EXCESIVO) Y (frecuencia ALTA) Y (nocturno LEVE) → PROBLEMATICO

### Adictivo
15. Si (horas EXCESIVO) Y (frecuencia ALTA) Y (nocturno MODERADO) → ADICTIVO
16. Si (horas EXCESIVO) Y (frecuencia ALTA) Y (nocturno SEVERO) → ADICTIVO
17. Si (horas EXCESIVO) Y (frecuencia MUY_ALTA) Y (nocturno MODERADO) → ADICTIVO
18. Si (horas EXCESIVO) Y (frecuencia MUY_ALTA) Y (nocturno SEVERO) → ADICTIVO
19. Si (horas ALTO) Y (frecuencia MUY_ALTA) Y (nocturno MODERADO) → ADICTIVO
20. Si (horas ALTO) Y (frecuencia MUY_ALTA) Y (nocturno SEVERO) → ADICTIVO
21. Si (frecuencia MUY_ALTA) Y (nocturno SEVERO) → ADICTIVO
22. Si (horas EXCESIVO) Y (nocturno SEVERO) → ADICTIVO

---

## Instalación

### Requisitos
- Python 3.7 o superior

### Pasos

1. Clonar el repositorio y acceder al directorio:
   ```bash
   cd SistemaDifTiempoCel
   ```

2. Crear y activar un entorno virtual:
   ```bash
   python -m venv .venv
   ```
    - Windows: `.venv\Scripts\activate`
    - macOS/Linux: `source .venv/bin/activate`

3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

---

## Dependencias

- `numpy` — Computaciones numéricas
- `scipy` — Dependencia de scikit-fuzzy
- `scikit-fuzzy` — Motor de lógica difusa
- `matplotlib` — Visualización de funciones de membresía

---

## Ejecución

```bash
python app.py
```

---

## Interfaz Gráfica

La interfaz está dividida en dos paneles:

**Panel izquierdo — Variables de Entrada**
- Slider de horas de uso diario (0 a 24)
- Slider de frecuencia de apertura (0 a 100)
- Slider de uso nocturno (0 a 7)
- Botón para resetear valores
- Botón para visualizar las funciones de membresía

**Panel derecho — Resultado**
- Valor numérico de 0 a 100
- Barra de progreso con código de colores
- Categoría del nivel detectado
- Descripción y recomendación

### Código de Colores

| Categoría | Rango | Color |
|-----------|-------|-------|
| SALUDABLE | 0 - 25 | Verde |
| MODERADO | 26 - 50 | Naranja |
| PROBLEMATICO | 51 - 75 | Rojo |
| ADICTIVO | 76 - 100 | Rojo oscuro |

---

## Ejemplos de Uso

| Caso | Horas | Frecuencia | Nocturno | Resultado esperado |
|------|-------|------------|----------|--------------------|
| Saludable | 2 | 10 | 0.5 | ~15 (Saludable) |
| Moderado | 5 | 25 | 1.0 | ~35 (Moderado) |
| Problemático | 10 | 50 | 3.0 | ~62 (Problemático) |
| Adictivo | 18 | 85 | 6.0 | ~90 (Adictivo) |

---

## Resolución de Problemas

**Error: No module named 'skfuzzy'**
```bash
pip install scikit-fuzzy
```

**Error: No module named 'scipy'**
```bash
pip install scipy
```

**Error: No module named 'tkinter'**
- Windows: Reinstalar Python marcando la opción de Tkinter
- Ubuntu/Debian: `sudo apt-get install python3-tk`
- macOS: `brew install python-tk`

---

## Información

Proyecto académico desarrollado para el curso de Sistemas Inteligentes.
Fecha: Febrero 2026