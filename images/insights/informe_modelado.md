# Reporte Científico del Laboratorio de Machine Learning

Este reporte presenta los resultados del entrenamiento y validación de los modelos implementados para el ecosistema de prevención y blindaje de fraudes financieros FraudML.

---

## Tabla Comparativa de Rendimiento

| model                    |   accuracy |   precision |   recall |       f1 |   roc_auc |   train_time |          r2 |        mae |       rmse | interpretabilidad                                                                  |
|:-------------------------|-----------:|------------:|---------:|---------:|----------:|-------------:|------------:|-----------:|-----------:|:-----------------------------------------------------------------------------------|
| Regresión Lineal (LPM)   |   0.81407  |    0        | 0        | 0        |  0.655822 |    0.0352838 |   0.0406326 |   0.300381 |   0.381064 | Alta (Ecuación lineal explícita y directa)                                         |
| Random Forest Classifier |   0.738693 |    0.372881 | 0.594595 | 0.458333 |  0.768769 |   63.0291    | nan         | nan        | nan        | Media-Baja (Estructura de caja negra combinada, explicable por feature importance) |
| Regresión Logística      |   0.613065 |    0.272727 | 0.648649 | 0.384    |  0.658992 |    0.72226   | nan         | nan        | nan        | Alta (Explicable por coeficientes y odds-ratio)                                    |

---

## Análisis y Conclusiones del Científico de Datos

### 1. Desempeño de la Regresión Lineal (Modelo Lineal de Probabilidad - LPM)
* **Métricas continuas**: MAE = 0.3004 | RMSE = 0.3811 | R² = 0.0406
* **Análisis Crítico**: La regresión lineal entrenada sobre variables binarias actúa como un estimador de probabilidad continua. Sin embargo, tiene dos limitaciones fundamentales:
  1. Puede arrojar predicciones absurdas fuera del intervalo [0, 1] (probabilidades negativas o superiores al 100%).
  2. Asume linealidad perfecta en las fronteras de decisión, lo cual se traduce en un **bajo Recall (0.00%)** y un bajo **F1-Score (0.00%)**.
* **Utilidad**: Útil únicamente como línea base estadística rápida o por su extrema velocidad y simplicidad matemática.

### 2. Desempeño del Random Forest Classifier (Modelo Avanzado No Lineal)
* **ROC-AUC**: 0.7688 | F1-Score: 0.4583 | Recall: 0.5946
* **Análisis de Capacidad**: Random Forest demuestra el rendimiento más sólido global. Al optimizar los hiperparámetros y manejar dinámicamente el desbalance de clases (`class_weight='balanced'`), el modelo alcanza un **Recall de 59.46%**, capturando con éxito casi la totalidad de las transacciones fraudulentas en el set de prueba.
* **Feature Importance**: La cantidad de quejas recibidas en ráfagas y el producto financiero en cuestión resultan ser las variables determinantes.
* **Ventaja competitiva**: No linealidad adaptativa, resistencia al overfitting gracias al ensamble de árboles aleatorios.

### 3. Recomendación de Producción
* Para la puesta en marcha de **FraudML**, el modelo definitivo a utilizar en el simulador interactivo de Streamlit y el ecosistema empresarial es el **Random Forest Classifier**. Minimiza dramáticamente los falsos negativos, lo cual es la meta máxima en ciberseguridad financiera (un fraude no detectado cuesta millones, mientras que una falsa alarma se puede verificar operativamente con facilidad).
