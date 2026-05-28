# Ficha de Visualización Analítica - Insights y Decisiones de Negocio

Este reporte recopila el análisis interpretativo de los gráficos generados durante la fase de Análisis Exploratorio de Datos (EDA) del Proyecto FraudML, con un enfoque apto para audiencias universitarias, científicas y corporativas.

---

## 1. Distribución de Clases (Desbalance del Target)
* **Gráfico de referencia**: `01_distribucion_fraude.png`
* **Interpretación técnica**: El dataset presenta un fuerte desbalance de clases, con un **18.7% de fraudes confirmados (1)** y un **81.3% de operaciones normales (0)**.
* **Insight de negocio**: Aunque el fraude representa la minoría de los casos (lo cual es natural en el sector financiero), una tasa cercana al 19% es considerablemente alta. Esto indica que las quejas que llegan a este canal ya están pre-filtradas y tienen un alto índice de sospecha.
* **Decisión en ML**: No podemos usar el "Accuracy" como única métrica de éxito. Si un modelo predijera siempre "No Fraude", tendría 81.3% de precisión pero detectaría el 0% de fraudes. Necesitamos priorizar **Recall (Sensibilidad)** y **ROC-AUC** para evitar falsos negativos catastróficos.

---

## 2. Relación y Correlación Lineal
* **Gráfico de referencia**: `02_heatmap_correlacion.png`
* **Interpretación técnica**: La correlación de Pearson muestra que las variables cuantitativas individuales tienen una correlación lineal débil a moderada con `es_fraude`. La variable `producto` y `tipo_entidad` presentan la correlación más robusta una vez codificadas.
* **Insight de negocio**: El fraude no es un evento lineal simple explicable por una sola variable (por ejemplo, el volumen de quejas por sí solo no garantiza que sea fraude). El fenómeno es de naturaleza **multivariada** y requiere combinaciones de dimensiones (Geografía + Tipo de Entidad + Producto).
* **Decisión en ML**: Los modelos de regresión lineal simple tendrán dificultades. Es mandatorio comparar con modelos basados en árboles (Random Forest) que son capaces de capturar interacciones no lineales y combinaciones jerárquicas complejas entre características.

---

## 3. Top 10 Productos Financieros
* **Gráfico de referencia**: `03_top_productos.png`
* **Interpretación técnica**: Los productos asociados a depósitos virtuales, billeteras móviles y **Tarjetas de Crédito** lideran el volumen absoluto de quejas y la cantidad de fraudes confirmados.
* **Insight de negocio**: Las herramientas de pago digital y crédito inmediato son los principales vectores de ataque para los ciberdelincuentes debido a la inmediatez de la transacción. Las cuentas de ahorro tradicionales representan un volumen alto de quejas pero un porcentaje menor de fraude directo.
* **Decisión en ML**: El modelo debe dar un peso significativo a la variable `producto`, convirtiéndose en una de las dimensiones predictoras más potentes del árbol.

---

## 4. Distribución de Volumen de Quejas (Boxplot)
* **Gráfico de referencia**: `04_boxplot_quejas.png`
* **Interpretación técnica**: El volumen de quejas recibidas en transacciones normales tiene una dispersión estrecha y concentrada en valores bajos (medianas bajas). Sin embargo, en eventos fraudulentos, el rango se ensancha sustancialmente, mostrando que el fraude suele ocurrir en ráfagas u olas masivas de reportes.
* **Insight de negocio**: El comportamiento del defraudador suele dejar huellas de frecuencia. Un pico repentino en las reclamaciones acumuladas para una entidad es un indicador de alarma crítico.
* **Decisión en ML**: La variable `cantidad_quejas_recibidas` requiere tratamiento de escala o capping (realizado en percentil 99) para evitar que los outliers distorsionen la frontera de decisión lineal del modelo.

---

## 5. Análisis Geográfico
* **Gráfico de referencia**: `05_geografia_fraude.png`
* **Interpretación técnica**: Bogotá, Antioquia y Valle del Cauca concentran el mayor número bruto de quejas. No obstante, al analizar la **tasa porcentual de fraude**, departamentos de menor volumen muestran picos proporcionales muy altos.
* **Insight de negocio**: El volumen absoluto está correlacionado con la densidad poblacional y económica (ciudades principales). Sin embargo, las zonas periféricas tienen mayor vulnerabilidad (tasa proporcional alta), posiblemente por menores controles de seguridad local o menor educación digital de los usuarios.
* **Decisión en ML**: El departamento es una variable fundamental de segmentación geográfica. No debe ignorarse la geografía en favor de la población para no desatender regiones vulnerables.
