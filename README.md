# 🚍 Análisis de Transporte Masivo con Inteligencia Artificial

## 📌 Descripción
Este proyecto implementa técnicas de aprendizaje no supervisado para analizar patrones de uso en un sistema de transporte masivo.

Se utiliza el algoritmo **K-Means** para identificar grupos de comportamiento en los usuarios, sin necesidad de datos etiquetados.

---

## 🎯 Objetivos

- Aplicar aprendizaje no supervisado
- Identificar patrones de demanda
- Analizar horas pico del transporte
- Optimizar la toma de decisiones

---

## 📊 Dataset

El dataset fue generado de forma sintética simulando condiciones reales del transporte urbano.

### Variables:

- `hora`: Hora del día (5 - 22)
- `pasajeros`: Número de usuarios
- `tiempo_espera`: Tiempo en minutos
- `dia_semana`: Día (1=Lunes, 7=Domingo)
- `clima`: 0=Soleado, 1=Lluvia

---

## 🧠 Modelo utilizado

Se utilizó el algoritmo de clustering:

### 🔹 K-Means

Pasos aplicados:

1. Carga de datos
2. Preprocesamiento (normalización con StandardScaler)
3. Método del codo para determinar K
4. Entrenamiento del modelo
5. Visualización de clusters

---

## 📈 Resultados

Se identificaron **3 grupos principales**:

- 🔵 Baja demanda
- 🟡 Demanda media
- 🔴 Alta demanda (horas pico)

Esto permite:
- Mejor planificación de rutas
- Ajuste en frecuencia de buses
- Optimización del servicio

---

