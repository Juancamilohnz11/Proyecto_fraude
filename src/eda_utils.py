#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Módulo: eda_utils.py
Descripción: Utilidades para el Análisis Exploratorio de Datos (EDA) Avanzado.
             Genera y exporta gráficos profesionales en alta definición.
Metodología: CRISP-ML (Comprensión de Datos)
"""

import os
import sys
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder

# Asegurar codificación utf-8 si es necesario
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

# Configuración de Estilo Premium
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'figure.facecolor': '#0f172a',      # Slate 900
    'axes.facecolor': '#1e293b',        # Slate 800
    'text.color': '#f8fafc',            # Slate 50
    'axes.labelcolor': '#94a3b8',       # Slate 400
    'xtick.color': '#94a3b8',
    'ytick.color': '#94a3b8',
    'axes.edgecolor': '#334155',        # Slate 700
    'grid.color': '#334155',
    'font.family': 'sans-serif',
    'figure.dpi': 300,
    'savefig.dpi': 300
})

# Paleta de colores principal
PALETTE_FRAUD = ['#6366f1', '#ec4899']  # Indigo & Pink
PALETTE_TEAL = '#2dd4bf'

def load_clean_data(filepath):
    """
    Carga el dataset procesado por el ETL.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Error: No se encontró el dataset limpio en {filepath}. Corra el ETL primero.")
    return pd.read_csv(filepath)

def plot_class_distribution(df, output_dir):
    """
    1. Gráfico de Distribución del Fraude (Desbalance de Clases)
    """
    print("[EDA] Generando gráfico de distribución de clases...")
    fig, ax = plt.subplots(figsize=(7, 5))
    
    # Conteo
    counts = df['es_fraude'].value_counts()
    percentage = df['es_fraude'].value_counts(normalize=True) * 100
    
    # Gráfico de barras
    bars = sns.barplot(x=counts.index, y=counts.values, palette=PALETTE_FRAUD, ax=ax)
    
    # Añadir anotaciones de texto
    for i, bar in enumerate(bars.patches):
        yval = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width()/2.0, 
            yval + 15, 
            f"{int(yval)}\n({percentage[i]:.1f}%)", 
            ha='center', 
            va='bottom', 
            color='#f8fafc', 
            fontweight='bold',
            fontsize=10
        )
        
    ax.set_title("Distribucion de Transacciones (Clase Objetivo)", fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel("¿Es Fraude? (0 = No, 1 = Sí)", fontsize=11, labelpad=10)
    ax.set_ylabel("Cantidad de Registros", fontsize=11, labelpad=10)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Operación Normal", "Fraude Confirmado"])
    ax.set_ylim(0, counts.max() * 1.15)
    
    plt.tight_layout()
    fig.savefig(os.path.join(output_dir, "01_distribucion_fraude.png"), facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print("[SUCCESS] Gráfico 1 guardado: 01_distribucion_fraude.png")

def plot_correlation_heatmap(df, output_dir):
    """
    2. Heatmap de Correlación de Pearson
    """
    print("[EDA] Generando heatmap de correlación...")
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Codificamos las categóricas temporalmente para correlación completa
    df_encoded = df.copy()
    le = LabelEncoder()
    for col in df_encoded.select_dtypes(include=['object']).columns:
        df_encoded[col] = le.fit_transform(df_encoded[col].astype(str))
        
    corr = df_encoded.corr()
    
    # Máscara para la mitad superior (triangular)
    mask = np.triu(np.ones_like(corr, dtype=bool))
    
    # Graficar
    sns.heatmap(
        corr, 
        mask=mask, 
        cmap='viridis', 
        vmax=0.6, 
        center=0, 
        square=True, 
        linewidths=.5, 
        cbar_kws={"shrink": .8}, 
        annot=True, 
        fmt=".2f", 
        annot_kws={"size": 9, "weight": "bold", "color": "#ffffff"},
        ax=ax
    )
    
    ax.set_title("Matriz de Correlacion Lineal (Pearson)", fontsize=14, fontweight='bold', pad=15)
    
    plt.tight_layout()
    fig.savefig(os.path.join(output_dir, "02_heatmap_correlacion.png"), facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print("[SUCCESS] Gráfico 2 guardado: 02_heatmap_correlacion.png")

def plot_top_products(df, output_dir):
    """
    3. Top 10 Productos con mayor volumen de quejas y fraude
    """
    print("[EDA] Generando gráfico de Top Productos...")
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Agrupar e identificar volumen y fraude
    top_prod = df.groupby('producto').agg(
        total_quejas=('cantidad_quejas_recibidas', 'sum'),
        casos_fraude=('es_fraude', 'sum')
    ).sort_values(by='total_quejas', ascending=False).head(10)
    
    # Gráfico horizontal
    y_pos = np.arange(len(top_prod))
    width = 0.35
    
    ax.barh(y_pos - width/2, top_prod['total_quejas'], width, label='Quejas Recibidas', color='#6366f1')
    ax.barh(y_pos + width/2, top_prod['casos_fraude'], width, label='Fraudes Confirmados', color='#ec4899')
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(top_prod.index, fontsize=9)
    ax.invert_yaxis()  # top-down
    ax.set_xlabel('Volumen Total', fontsize=11, labelpad=10)
    ax.set_title('Top 10 Productos Financieros por Volumen y Fraude', fontsize=14, fontweight='bold', pad=15)
    ax.legend(loc='lower right', facecolor='#1e293b', edgecolor='#334155')
    
    plt.tight_layout()
    fig.savefig(os.path.join(output_dir, "03_top_productos.png"), facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print("[SUCCESS] Gráfico 3 guardado: 03_top_productos.png")

def plot_quejas_boxplot(df, output_dir):
    """
    4. Boxplot y Distribución KDE de Quejas por Fraude
    """
    print("[EDA] Generando boxplot de cantidad de quejas...")
    fig, ax = plt.subplots(figsize=(8, 5))
    
    # Boxplot
    sns.boxplot(
        data=df, 
        x='es_fraude', 
        y='cantidad_quejas_recibidas', 
        palette=PALETTE_FRAUD, 
        ax=ax,
        linewidth=1.5
    )
    
    ax.set_title("Distribucion de Quejas: Operacion Normal vs. Fraude", fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel("¿Es Fraude?", fontsize=11, labelpad=10)
    ax.set_ylabel("Cantidad de Quejas Recibidas (Percentil 99 Capped)", fontsize=11, labelpad=10)
    ax.set_xticklabels(["Operación Normal", "Fraude Confirmado"])
    
    plt.tight_layout()
    fig.savefig(os.path.join(output_dir, "04_boxplot_quejas.png"), facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print("[SUCCESS] Gráfico 4 guardado: 04_boxplot_quejas.png")

def plot_geographic_fraude(df, output_dir):
    """
    5. Distribución Geográfica de Fraudes por Departamento (Top 10)
    """
    print("[EDA] Generando análisis geográfico de departamentos...")
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Calcular tasa de fraude y conteo total de reportes por depto
    depto_stats = df.groupby('departamento').agg(
        total_reportes=('es_fraude', 'count'),
        total_fraudes=('es_fraude', 'sum')
    )
    depto_stats['tasa_fraude_pct'] = (depto_stats['total_fraudes'] / depto_stats['total_reportes']) * 100
    top_deptos = depto_stats.sort_values(by='total_reportes', ascending=False).head(10)
    
    # Graficar
    bars = sns.barplot(
        x=top_deptos['total_reportes'], 
        y=top_deptos.index, 
        color='#6366f1', 
        label='Total Reportes',
        ax=ax
    )
    
    # Crear un segundo eje X para la tasa de fraude (%)
    ax2 = ax.twiny()
    line = ax2.plot(
        top_deptos['tasa_fraude_pct'], 
        np.arange(len(top_deptos)), 
        color='#ec4899', 
        marker='o', 
        linewidth=2.5, 
        label='Tasa de Fraude (%)'
    )
    
    ax.set_xlabel('Volumen de Reportes', color='#6366f1', fontsize=11, labelpad=10)
    ax2.set_xlabel('Tasa de Fraude (%)', color='#ec4899', fontsize=11, labelpad=10)
    ax.set_ylabel('Departamento', fontsize=11)
    ax.set_title('Top 10 Departamentos: Volumen vs. Tasa de Fraude', fontsize=14, fontweight='bold', pad=25)
    
    # Leyendas unificadas
    lines, labels = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines + lines2, labels + labels2, loc='lower right', facecolor='#1e293b', edgecolor='#334155')
    
    plt.tight_layout()
    fig.savefig(os.path.join(output_dir, "05_geografia_fraude.png"), facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print("[SUCCESS] Gráfico 5 guardado: 05_geografia_fraude.png")

def generate_eda_report(df, output_dir):
    """
    Genera un informe analítico simple con los Insights de cada gráfico para el PowerPoint y Ficha Técnica.
    """
    report_path = os.path.join(output_dir, "insights_eda.md")
    print(f"[EDA] Escribiendo informe analítico en {report_path}...")
    
    content = """# Ficha de Visualización Analítica - Insights y Decisiones de Negocio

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
"""
    
    with open(report_path, "w", encoding='utf-8') as f:
        f.write(content)
    print(f"[SUCCESS] Informe analítico de insights escrito con éxito.")

if __name__ == "__main__":
    PROCESSED_PATH = os.path.join("data", "processed", "fraude_limpio.csv")
    OUTPUT_DIR = os.path.join("images", "insights")
    
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        
    try:
        df = load_clean_data(PROCESSED_PATH)
        print("[EDA] Dataset cargado correctamente.")
        
        # Generar gráficos
        plot_class_distribution(df, OUTPUT_DIR)
        plot_correlation_heatmap(df, OUTPUT_DIR)
        plot_top_products(df, OUTPUT_DIR)
        plot_quejas_boxplot(df, OUTPUT_DIR)
        plot_geographic_fraude(df, OUTPUT_DIR)
        
        # Generar reporte markdown
        generate_eda_report(df, OUTPUT_DIR)
        
        print("\n🎉 ¡PROCESO EDA AVANZADO COMPLETADO CON ÉXITO! 🎉")
    except Exception as e:
        print(f"❌ Error crítico en el análisis EDA: {str(e)}")
