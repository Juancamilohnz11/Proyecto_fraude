# 🛡️ FraudML: Ecosistema de Blindaje Predictivo de IA

Bienvenido a **FraudML**, una plataforma analítica de grado corporativo diseñada bajo la metodología **CRISP-ML** para predecir, interceptar y mitigar transacciones financieras fraudulentas en tiempo real utilizando Inteligencia Artificial.

Este proyecto ha sido diseñado y desarrollado con los más altos estándares científicos y de ingeniería de software, transformando un análisis básico de datos en un activo de portafolio profesional y una herramienta de exposición académica de alto impacto.

---

## 🎯 Objetivo General del Proyecto

Desarrollar y desplegar un ecosistema predictivo de extremo a extremo capaz de clasificar quejas y reclamaciones bancarias en tiempo real, distinguiendo operaciones legítimas ordinarias de ataques criminales de **suplantación de identidad** y **transacciones no reconocidas**.

---

## ⚙️ Arquitectura del Flujo Metodológico (CRISP-ML)

El ecosistema está estructurado en 4 fases rígidas y reproducibles:

```mermaid
graph TD
    A[data/raw/fraude.csv] -->|src/etl.py| B[data/processed/fraude_limpio.csv]
    B -->|src/eda_utils.py| C[images/insights/ Visualizaciones]
    B -->|src/modeling.py| D[models/ Modelos serializados .pkl]
    D -->|dashboard/app.py| E[Streamlit Dashboard Console]
    C -->|src/pptx_generator.py| F[presentation/presentacion.pptx]
    E -->|Real-time Prediction| G[Toma de Decisiones de Negocio]
```

1. **Extracción y Limpieza (ETL):** Ingesta automática, remoción de registros duplicados exactos, imputación de nulos geográficos y capping de outliers cuantitativos en el percentil 99 para normalizar la frontera lineal del clasificador.
2. **Análisis Exploratorio Visual (EDA):** Identificación de tasas proporcionales de fraude regionales, desbalance de clases del target y mapeo de canales vulnerables (Tarjetas de Crédito y Billeteras Digitales).
3. **Modelado y Optimización de IA:** Entrenamiento paralelo de Regresión Lineal (LPM), Regresión Logística y un Random Forest Classifier optimizado mediante validación cruzada (`GridSearchCV`) y balanceo de pesos.
4. **Despliegue Interactivo:** Puesta en marcha de una consola operativa interactiva de riesgo en Streamlit y un portal web inmersivo en HTML5/JS con un simulador integrado.

---

## 📂 Estructura de Directorios

```text
streamlit/
├── data/
│   ├── raw/                  # Dataset original (fraude.csv)
│   └── processed/            # Dataset limpio y transformado (fraude_limpio.csv)
├── notebooks/
│   ├── 01_ETL_Fraude.ipynb   # ETL documentado paso a paso
│   ├── 02_EDA_Fraude.ipynb   # EDA visual interactivo profundo
│   └── 03_Model_Fraude.ipynb # Modelado, optimización y métricas
├── models/
│   ├── lr_model.pkl          # Regresión Logística serializada
│   ├── linear_model.pkl      # Regresión Lineal (LPM) serializada
│   ├── rf_model.pkl          # Random Forest optimizado serializado
│   └── encoders.pkl          # LabelEncoders categóricos
├── src/
│   ├── etl.py                # Pipeline modular de ETL
│   ├── eda_utils.py          # Generador y exportador de visualizaciones del EDA
│   ├── modeling.py           # Pipeline de entrenamiento y evaluación
│   └── pptx_generator.py     # Generador automático del PowerPoint de exposición
├── dashboard/
│   └── app.py                # Dashboard Streamlit premium alternativo
├── presentation/
│   ├── presentacion.pptx     # Presentación PowerPoint premium de 16 diapositivas
│   └── guion_exposicion.md   # Guion de exposición detallado para el ponente
├── images/
│   ├── insights/             # Gráficos exportados en alta definición para el PowerPoint
│   └── ui/                   # Recursos visuales de la interfaz
├── docs/
│   └── ficha_tecnica.md      # Ficha técnica y diccionario de variables
├── index.html                # Landing page inmersiva en HTML5/JS con simulador local
├── app.py                    # Aplicación de Streamlit en la raíz (ejecución directa)
├── requirements.txt          # Requerimientos de dependencias del ecosistema
└── README.md                 # El presente portal instructivo
```

---

## 📈 Resultados Científicos & Comparativa de Modelos

| Métrica Predictiva | Regresión Lineal (LPM) | Regresión Logística | Random Forest (Optimizado) |
| :--- | :---: | :---: | :---: |
| **Accuracy (Exactitud)** | 81.4% | 61.3% | **73.9%** |
| **Precisión (Falsas Alarmas)** | 0.0% | 27.3% | **37.3%** |
| **Recall (Sensibilidad)** | 0.0% | **64.9%** | **59.5%** |
| **F1-Score (Equilibrio)** | 0.0% | 38.4% | **45.8%** |
| **ROC-AUC (Discriminación)** | 0.66 | 0.66 | **0.77** |
| **Interpretabilidad** | Alta | Alta | Media-Baja (Vía Feature Importance) |

### Conclusiones de Negocio de la IA:
*   **La Regresión Lineal (LPM)** no es apta para este desbalance de clases de forma directa, arrojando un Recall nulo (0.0%).
*   **La Regresión Logística** ofrece un buen Recall pero inunda la operación bancaria con falsas alarmas (Precisión de solo 27.2%).
*   **El Random Forest** es elegido como el **modelo dominante de producción** al alcanzar el mayor **ROC-AUC (0.77)** y el F1-Score más robusto y equilibrado, controlando los costos operacionales del negocio.

---

## 🚀 Guía de Instalación y Ejecución

### Prerrequisitos:
Asegúrate de contar con Python 3.8 o superior instalado en tu sistema Windows.

### 1. Clonar el espacio de trabajo e instalar dependencias:
Abre tu PowerShell en el directorio del proyecto y ejecuta:
```bash
pip install -r requirements.txt
```

### 2. Ejecutar el Pipeline Completo por Consola:
Puedes correr cada módulo modular de forma secuencial:
```bash
# Paso 1: Ejecutar el ETL para limpiar y estandarizar datos
python src/etl.py

# Paso 2: Generar y exportar visualizaciones analíticas de alta definición
python src/eda_utils.py

# Paso 3: Entrenar, evaluar y serializar los modelos de IA
python src/modeling.py

# Paso 4: Generar automáticamente la presentación de PowerPoint
python src/pptx_generator.py
```

### 3. Levantar la Consola Interactiva de Streamlit:
Para interactuar con el simulador en tiempo real y el dashboard visual completo:
```bash
streamlit run app.py
```

### 4. Abrir la Landing Page Futurista:
Simplemente haz doble clic sobre el archivo `index.html` en el explorador de archivos de Windows o levántalo mediante cualquier servidor local (como Live Server en VS Code). Cuenta con gráficos interactivos dinámicos de **Plotly.js** y un **simulador de riesgo autónomo en JS**.

---

## 📢 Guía de Exposición Universitaria

Si vas a presentar este proyecto ante un jurado o junta directiva:
1. Dirígete a la carpeta `presentation/` y abre la presentación PowerPoint premium generada automáticamente: [presentacion.pptx](file:///C:/Users/Juanc/OneDrive/Desktop/Bases%20de%20Machine%20Learning/Streamlit/presentation/presentacion.pptx).
2. Lee el guion paso a paso redactado en [guion_exposicion.md](file:///C:/Users/Juanc/OneDrive/Desktop/Bases%20de%20Machine%20Learning/Streamlit/presentation/guion_exposicion.md) para defender cada métrica y decisión con solvencia técnica.
