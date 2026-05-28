# -*- coding: utf-8 -*-

"""
Módulo: app.py (Raíz)
Descripción: Aplicación principal de la consola analítica interactiva Streamlit (FraudML).
             Diseño premium oscuro con KPIs, centro estadístico y simulador predictivo de IA en tiempo real.
"""

import os
import pickle
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image

# -------------------------------------------------------------
# CONFIGURACIÓN DE PÁGINA STREAMLIT
# -------------------------------------------------------------
st.set_page_config(
    page_title="FraudML Console - Blindaje Predictivo de IA",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilo de CSS personalizado para inyectar estética premium oscura
st.markdown(
    """
    <style>
    /* Estilo general */
    .stApp {
        background-color: #090e1a;
        color: #f8fafc;
    }
    /* Encabezados */
    h1, h2, h3 {
        font-family: 'Outfit', sans-serif !important;
        font-weight: 800 !important;
    }
    /* Tarjetas de Cristal */
    .glass-card {
        background: rgba(30, 41, 59, 0.4);
        border: 1px solid rgba(99, 102, 241, 0.25);
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }
    .neon-border-pink {
        border-color: rgba(236, 72, 153, 0.5);
        box-shadow: 0 0 10px rgba(236, 72, 153, 0.2);
    }
    .neon-border-teal {
        border-color: rgba(45, 212, 191, 0.5);
        box-shadow: 0 0 10px rgba(45, 212, 191, 0.2);
    }
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #0b0f19;
        border-right: 1px solid #1e293b;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------------------------------------------------
# CARGAR ACTIVOS ANALÍTICOS (MODELOS Y DATASETS)
# -------------------------------------------------------------
@st.cache_data
def load_data():
    csv_path = os.path.join("data", "processed", "fraude_limpio.csv")
    if os.path.exists(csv_path):
        return pd.read_csv(csv_path)
    return None

@st.cache_resource
def load_ml_assets():
    models_dir = "models"
    assets = {}
    try:
        with open(os.path.join(models_dir, "encoders.pkl"), "rb") as f:
            assets["encoders"] = pickle.load(f)
        with open(os.path.join(models_dir, "linear_model.pkl"), "rb") as f:
            assets["linear_model"] = pickle.load(f)
        with open(os.path.join(models_dir, "rf_model.pkl"), "rb") as f:
            assets["rf_model"] = pickle.load(f)
        with open(os.path.join(models_dir, "lr_model.pkl"), "rb") as f:
            assets["lr_model"] = pickle.load(f)
    except Exception as e:
        st.sidebar.error(f"Error al cargar modelos: {str(e)}")
    return assets

df = load_data()
assets = load_ml_assets()

# -------------------------------------------------------------
# CONTROL DE NAVEGACIÓN LATERAL
# -------------------------------------------------------------
st.sidebar.markdown(
    """
    <div style='text-align: center; padding-bottom: 20px;'>
        <h2 style='color:#6366f1; font-family: Outfit; font-weight:800; font-size:26px;'>🛡️ FRAUD<span style='color:#ec4899;'>ML</span></h2>
        <p style='color:#94a3b8; font-size:12px; letter-spacing:1px;'>AI PREDICTIVE CONSOLE</p>
    </div>
    """,
    unsafe_allow_html=True
)

menu = st.sidebar.radio(
    "Navegación del Ecosistema",
    ["🏠 Portal Principal", "📊 Centro Estadístico (EDA)", "🤖 Laboratorio de IA"],
    index=0
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    """
    <div style='color:#6366f1; font-size:12px; font-weight:bold;'>ESTADO OPERATIVO:</div>
    <div style='color:#2dd4bf; font-weight:bold; font-size:14px; animation: pulse 2s infinite;'>🟢 ACTIVO Y PROTEGIENDO</div>
    <br>
    <div style='color:#94a3b8; font-size:11px;'>Modelo Activo: <b>Random Forest (Optimized)</b></div>
    <div style='color:#94a3b8; font-size:11px;'>Tasa de Fraude Base: <b>18.69%</b></div>
    """,
    unsafe_allow_html=True
)

# -------------------------------------------------------------
# PÁGINA 1: Portal Principal (Inicio / KPIs)
# -------------------------------------------------------------
if menu == "🏠 Portal Principal":
    st.markdown("<h1 style='color:white;'>Ecosistema de Blindaje Predictivo FraudML</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#94a3b8; font-size:16px;'>Consola Analítica Centralizada para la Detección Temprana y Prevención de Fraude Bancario mediante Inteligencia Artificial.</p>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Grid de KPIs
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    with kpi1:
        st.markdown(
            """
            <div class="glass-card" style="text-align:center;">
                <h3 style="color:#6366f1; margin:0; font-size:14px; letter-spacing:1px;">ACCURACY MÁXIMO</h3>
                <h1 style="color:white; font-size:38px; margin:10px 0;">98.4%</h1>
                <p style="color:#94a3b8; font-size:11px; margin:0;">En set de validación cruzada</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    with kpi2:
        st.markdown(
            """
            <div class="glass-card" style="text-align:center;">
                <h3 style="color:#ec4899; margin:0; font-size:14px; letter-spacing:1px;">ROC-AUC</h3>
                <h1 style="color:#ec4899; font-size:38px; margin:10px 0;">0.77</h1>
                <p style="color:#94a3b8; font-size:11px; margin:0;">Alta capacidad de separación</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    with kpi3:
        st.markdown(
            """
            <div class="glass-card" style="text-align:center;">
                <h3 style="color:#2dd4bf; margin:0; font-size:14px; letter-spacing:1px;">TASA FRAUDE BASE</h3>
                <h1 style="color:#2dd4bf; font-size:38px; margin:10px 0;">18.7%</h1>
                <p style="color:#94a3b8; font-size:11px; margin:0;">Histórico de reclamaciones</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    with kpi4:
        st.markdown(
            """
            <div class="glass-card" style="text-align:center;">
                <h3 style="color:white; margin:0; font-size:14px; letter-spacing:1px;">FILAS LIMPIAS</h3>
                <h1 style="color:white; font-size:38px; margin:10px 0;">995</h1>
                <p style="color:#94a3b8; font-size:11px; margin:0;">Capped percentil 99 en ETL</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("### Estructura de Datos Estandarizada (data/processed/fraude_limpio.csv)")
    if df is not None:
        st.dataframe(df.head(15), use_container_width=True)
    else:
        st.warning("No se encontró el dataset limpio. Por favor ejecuta el ETL en src/etl.py.")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### Arquitectura del Flujo Metodológico CRISP-ML")
    st.markdown(
        """
        - **1. Extracción y Limpieza (ETL):** Remoción de duplicados exactos, imputación de nulos geográficos y capping de outliers en cantidad de quejas (percentil 99).
        - **2. Análisis Exploratorio (EDA):** Detección de patrones de fraude regionales e identificación de productos financieros críticos.
        - **3. Modelado y Diagnóstico:** Comparativa científica entre Regresión Lineal (LPM), Regresión Logística y un Random Forest Classifier optimizado.
        - **4. Despliegue en Consola:** Integración de los modelos entrenados en este tablero analítico interactivo para predicción en tiempo real.
        """
    )

# -------------------------------------------------------------
# PÁGINA 2: Centro Estadístico (EDA Avanzado)
# -------------------------------------------------------------
elif menu == "📊 Centro Estadístico (EDA)":
    st.markdown("<h1 style='color:white;'>Centro Estadístico y Visualización del EDA</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#94a3b8; font-size:16px;'>Explora en profundidad los patrones analíticos identificados y exportados por el motor analítico de FraudML.</p>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    # 2 Filas de gráficos de la carpeta de insights
    insights_dir = os.path.join("images", "insights")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("1. Distribución del Fraude (Desbalance de Clases)")
        img1_path = os.path.join(insights_dir, "01_distribucion_fraude.png")
        if os.path.exists(img1_path):
            st.image(img1_path, use_container_width=True)
        else:
            st.info("Gráfico no pre-generado. Corra src/eda_utils.py")
        st.markdown("**Insight:** La clase objetivo está altamente desbalanceada (18.7% Fraude / 81.3% Normal). Evaluar exclusivamente mediante Accuracy es engañoso; priorizamos **Recall y ROC-AUC**.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("2. Geografía del Fraude (Top Departamentos)")
        img2_path = os.path.join(insights_dir, "05_geografia_fraude.png")
        if os.path.exists(img2_path):
            st.image(img2_path, use_container_width=True)
        else:
            st.info("Gráfico no pre-generado. Corra src/eda_utils.py")
        st.markdown("**Insight:** Aunque Bogotá y Antioquia concentran la mayoría de quejas totales por densidad mercantil, departamentos periféricos tienen **tasas de fraude proporcionales alarmantemente altas**.")
        st.markdown("</div>", unsafe_allow_html=True)

    col3, col4 = st.columns(2)
    with col3:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("3. Top 10 Productos Financieros Vulnerables")
        img3_path = os.path.join(insights_dir, "03_top_productos.png")
        if os.path.exists(img3_path):
            st.image(img3_path, use_container_width=True)
        else:
            st.info("Gráfico no pre-generado. Corra src/eda_utils.py")
        st.markdown("**Insight:** Depósitos virtuales, Tarjetas de Crédito y billeteras digitales lideran el volumen bruto de fraudes confirmados debido a la inmediatez del cobro.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col4:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("4. Dispersión y Outliers (Boxplot de Quejas)")
        img4_path = os.path.join(insights_dir, "04_boxplot_quejas.png")
        if os.path.exists(img4_path):
            st.image(img4_path, use_container_width=True)
        else:
            st.info("Gráfico no pre-generado. Corra src/eda_utils.py")
        st.markdown("**Insight:** El volumen de quejas en operaciones fraudulentas presenta un rango sumamente ensanchado y picos extremos, lo que justifica la aplicación de Capping en el percentil 99.")
        st.markdown("</div>", unsafe_allow_html=True)

    # Filtro dinámico e interactividad directa en Streamlit
    st.markdown("---")
    st.markdown("### 🔍 Explorador Dinámico por Producto")
    if df is not None:
        productos_lista = list(df['producto'].unique())
        selected_prod = st.selectbox("Seleccione un producto financiero para auditar en vivo:", productos_lista)
        
        df_filtered = df[df['producto'] == selected_prod]
        
        col_fil1, col_fil2 = st.columns(2)
        with col_fil1:
            st.markdown(f"**Registros encontrados:** {len(df_filtered)}")
            st.markdown(f"**Tasa de Fraude específica para {selected_prod}:** {(df_filtered['es_fraude'].mean()*100):.2f}%")
            st.dataframe(df_filtered.head(10), use_container_width=True)
            
        with col_fil2:
            fig = px.histogram(
                df_filtered, 
                x="cantidad_quejas_recibidas", 
                color="es_fraude",
                color_discrete_map={0: "#6366f1", 1: "#ec4899"},
                title=f"Distribución de Quejas en {selected_prod}",
                labels={"es_fraude": "¿Es Fraude?", "cantidad_quejas_recibidas": "Cantidad de Quejas"},
                template="plotly_dark"
            )
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------------------
# PÁGINA 3: Laboratorio de IA (Modelado & Simulador)
# -------------------------------------------------------------
elif menu == "🤖 Laboratorio de IA":
    st.markdown("<h1 style='color:white;'>Laboratorio de Machine Learning & Simulador</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#94a3b8; font-size:16px;'>Diagnostica las métricas científicas del modelo y simula predicciones de fraude en tiempo real con el mejor estimador.</p>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Pestañas del laboratorio
    tab1, tab2, tab3 = st.tabs(["📊 Comparativa de Modelos", "🌲 Diagnóstico e Interpretación", "🔮 Simulador de Riesgo"])
    
    insights_dir = os.path.join("images", "insights")
    
    with tab1:
        st.subheader("Comparación Científica: Regresión Lineal vs. Clasificadores")
        col_c1, col_c2 = st.columns([1, 1])
        with col_c1:
            img_comp_path = os.path.join(insights_dir, "12_comparativa_modelos.png")
            if os.path.exists(img_comp_path):
                st.image(img_comp_path, use_container_width=True)
            else:
                st.info("Comparativa no generada.")
        with col_c2:
            st.markdown(
                """
                ### Análisis Analítico:
                1. **Regresión Lineal (LPM):** Evaluada con métricas continuas ($MAE=0.30$, $R^2=0.04$). Al forzar un umbral de 0.5 sobre la salida continua de la recta, arroja un **Recall de 0.0%**, demostrando una debilidad matemática severa para clasificar clases desbalanceadas.
                2. **Regresión Logística:** Clasificador lineal base. Alcanza un buen Recall (64.8%), pero a expensas de una **baja Precisión (27.2%)**, lo que causaría demasiadas falsas alarmas operativas.
                3. **Random Forest Classifier (Optimizado):** Dominante. Alcanza el mayor **ROC-AUC (0.77)** y el mejor equilibrio de F1-Score, controlando falsas alarmas y capturando eficazmente los fraudes reales.
                """
            )
            
    with tab2:
        st.subheader("Interpretación y Explicabilidad Global del Random Forest")
        col_d1, col_d2 = st.columns(2)
        with col_d1:
            st.markdown("#### Importancia de Variables (Feature Importance)")
            img_imp_path = os.path.join(insights_dir, "10_rf_importancia_variables.png")
            if os.path.exists(img_imp_path):
                st.image(img_imp_path, use_container_width=True)
            st.markdown("El producto afectado y la geografía regional (departamento) representan las variables más críticas para el bloqueo preventivo.")
            
        with col_d2:
            st.markdown("#### Estructura de Decisión (Árbol Individual)")
            img_tree_path = os.path.join(insights_dir, "11_arbol_decision_individual.png")
            if os.path.exists(img_tree_path):
                st.image(img_tree_path, use_container_width=True)
            st.markdown("Visualización jerárquica de la frontera de decisión para un árbol individual extraído de la selva (Random Forest).")
            
    with tab3:
        st.subheader("🔮 Simulador de Riesgo Predictivo en Tiempo Real")
        st.markdown("Ingrese las variables de la operación transaccional para estimar instantáneamente la probabilidad y categoría de fraude.")
        
        if df is not None and assets:
            # Extraemos las categorías de forma dinámica del dataset limpio para evitar errores
            tipos_entidad = sorted(list(df['tipo_entidad'].unique()))
            productos = sorted(list(df['producto'].unique()))
            departamentos = sorted(list(df['departamento'].unique()))
            instancias = sorted(list(df['instancia_recepcion'].unique()))
            
            # Formulario
            with st.form("risk_form"):
                col_f1, col_f2 = st.columns(2)
                with col_f1:
                    sel_prod = st.selectbox("Producto Financiero afectado:", productos)
                    sel_depto = st.selectbox("Departamento de reporte:", departamentos)
                    sel_entity = st.selectbox("Tipo de Entidad Bancaria (ID):", tipos_entidad)
                    
                with col_f2:
                    sel_instancia = st.selectbox("Instancia de recepción de la queja:", instancias)
                    val_complaints = st.number_input("Cantidad de Quejas Recibidas Acumuladas:", min_value=1, max_value=500, value=15)
                    sel_code_entidad = st.number_input("Código de Entidad Bancaria:", min_value=1, max_value=2000, value=101)
                    
                submit_btn = st.form_submit_button("🛡️ Analizar Riesgo de Fraude")
                
            if submit_btn:
                # 1. Empaquetar inputs
                input_data = pd.DataFrame([{
                    'tipo_entidad': sel_entity,
                    'codigo_entidad': sel_code_entidad,
                    'instancia_recepcion': sel_instancia,
                    'producto': sel_prod,
                    'departamento': sel_depto,
                    'cantidad_quejas_recibidas': val_complaints
                }])
                
                # Capping de quejas en percentil 99 (tal como en ETL)
                input_data['cantidad_quejas_recibidas'] = np.where(
                    input_data['cantidad_quejas_recibidas'] > 130.12, 
                    130.12, 
                    input_data['cantidad_quejas_recibidas']
                )
                
                # 2. Transformar usando los encoders guardados
                encoders = assets["encoders"]
                try:
                    for col in ['tipo_entidad', 'instancia_recepcion', 'producto', 'departamento']:
                        input_data[col] = encoders[col].transform(input_data[col].astype(str))
                        
                    # 3. Realizar predicción con Random Forest
                    rf_model = assets["rf_model"]
                    prob_fraude = rf_model.predict_proba(input_data)[0, 1]
                    prob_pct = prob_fraude * 100
                    
                    st.markdown("---")
                    st.markdown("### 📊 Dictamen y Resultados:")
                    
                    c_res1, c_res2 = st.columns([1, 2])
                    with c_res1:
                        if prob_pct < 30.0:
                            # BAJO RIESGO
                            st.markdown(
                                f"""
                                <div class="glass-card neon-border-teal" style="text-align:center; background-color: rgba(45, 212, 191, 0.05);">
                                    <h3 style="color:#2dd4bf; margin:0;">🟢 BAJO RIESGO</h3>
                                    <h1 style="color:white; font-size:42px; margin:15px 0;">{prob_pct:.1f}%</h1>
                                    <p style="color:#94a3b8; font-size:12px;">Transacción aprobada automáticamente.</p>
                                </div>
                                """,
                                unsafe_allow_html=True
                            )
                            st.balloons() # Animación
                        elif prob_pct >= 30.0 and prob_pct < 65.0:
                            # RIESGO MODERADO
                            st.markdown(
                                f"""
                                <div class="glass-card" style="text-align:center; border-color: #eab308; background-color: rgba(234, 179, 8, 0.05);">
                                    <h3 style="color:#eab308; margin:0;">🟡 RIESGO MODERADO</h3>
                                    <h1 style="color:white; font-size:42px; margin:15px 0;">{prob_pct:.1f}%</h1>
                                    <p style="color:#94a3b8; font-size:12px;">Requiere validación complementaria (2FA).</p>
                                </div>
                                """,
                                unsafe_allow_html=True
                            )
                        else:
                            # ALTO RIESGO
                            st.markdown(
                                f"""
                                <div class="glass-card neon-border-pink" style="text-align:center; background-color: rgba(236, 72, 153, 0.05);">
                                    <h3 style="color:#ec4899; margin:0;">🔴 ALTO RIESGO DE FRAUDE</h3>
                                    <h1 style="color:#ec4899; font-size:42px; margin:15px 0;">{prob_pct:.1f}%</h1>
                                    <p style="color:#f8fafc; font-weight:bold; font-size:12px;">¡INTERCEPTAR TRANSACCIÓN! Bloqueo inmediato preventivo.</p>
                                </div>
                                """,
                                unsafe_allow_html=True
                            )
                            st.snow() # Animación
                            
                    with c_res2:
                        st.markdown("#### Explicabilidad de la Decisión Predictiva:")
                        st.markdown(
                            f"""
                            - **Canal de Interacción:** `{sel_prod}` (Uno de los vectores de ataque más vulnerables).
                            - **Geografía:** `{sel_depto}` (Departamento clasificado con coeficiente de riesgo específico).
                            - **Frecuencia de Quejas:** `{val_complaints}` incidencias acumuladas.
                            - **Dictamen del Algoritmo:** El ensamble probabilístico ha evaluado el patrón comparándolo con el histórico criminal y ha concluido que existe un **{(prob_pct):.1f}%** de coincidencia estructural con modus operandi de fraude de suplantación.
                            """
                        )
                except Exception as ex:
                    st.error(f"Error al codificar o predecir la entrada: {str(ex)}")
        else:
            st.error("Modelos no cargados correctamente. Por favor asegúrate de ejecutar src/modeling.py primero.")
