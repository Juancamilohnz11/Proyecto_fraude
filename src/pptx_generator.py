#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Módulo: pptx_generator.py
Descripción: Generador automático de presentación de PowerPoint (.pptx)
             de 16 diapositivas con diseño premium oscuro, minimalista y corporativo.
"""

import os
import sys
import subprocess

# Asegurar codificación utf-8 si es necesario
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

# Autoinstalador de python-pptx si es requerido
try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
    from pptx.enum.shapes import MSO_SHAPE
except ImportError:
    print("[INFO] Librería python-pptx no detectada. Instalando...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-pptx"])
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
    from pptx.enum.shapes import MSO_SHAPE

# -------------------------------------------------------------
# PALETA DE COLORES NEÓN PREMIUM (ESTILO OSCURO)
# -------------------------------------------------------------
COLOR_BG = RGBColor(15, 23, 42)          # Slate 900 (Fondo General Oscuro)
COLOR_CARD = RGBColor(30, 41, 59)        # Slate 800 (Fondo de Contenedores de Cristal)
COLOR_TEXT_MAIN = RGBColor(248, 250, 252) # Slate 50 (Texto Principal)
COLOR_TEXT_MUTED = RGBColor(148, 163, 184) # Slate 400 (Texto Secundario)
COLOR_NEON_INDIGO = RGBColor(99, 102, 241) # Indigo (Acento Primario)
COLOR_NEON_PINK = RGBColor(236, 72, 153)  # Pink (Alerta / Fraude)
COLOR_NEON_TEAL = RGBColor(45, 212, 191)  # Teal (Seguridad / Éxito)

def apply_background(slide):
    """
    Crea un rectángulo del tamaño de la diapositiva para que actúe de fondo oscuro uniforme.
    """
    # Diapositiva Widescreen estándar: 13.33 x 7.5 pulgadas
    left = top = Inches(0)
    width = Inches(13.33)
    height = Inches(7.5)
    
    bg_shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, width, height
    )
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = COLOR_BG
    bg_shape.line.fill.background() # Sin bordes
    return bg_shape

def create_glass_card(slide, left, top, width, height, border_color=COLOR_NEON_INDIGO):
    """
    Crea un contenedor estilizado para simular tarjetas de cristal premium.
    """
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = COLOR_CARD
    card.line.color.rgb = border_color
    card.line.width = Pt(1.5)
    return card

def add_slide_header(slide, title_text, category_text="DETECCIÓN DE FRAUDE FINANCIERO"):
    """
    Añade un encabezado unificado para todas las diapositivas de contenido.
    """
    # Categoría (Pre-título neón pequeño)
    cat_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.4), Inches(12), Inches(0.4))
    tf_cat = cat_box.text_frame
    tf_cat.word_wrap = True
    tf_cat.margin_left = tf_cat.margin_top = tf_cat.margin_right = tf_cat.margin_bottom = 0
    p_cat = tf_cat.paragraphs[0]
    p_cat.text = category_text.upper()
    p_cat.font.name = 'Segoe UI'
    p_cat.font.size = Pt(9)
    p_cat.font.bold = True
    p_cat.font.color.rgb = COLOR_NEON_TEAL
    
    # Título Principal
    title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.7), Inches(12), Inches(0.8))
    tf_title = title_box.text_frame
    tf_title.word_wrap = True
    tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.name = 'Segoe UI'
    p_title.font.size = Pt(24)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_TEXT_MAIN

def generate_presentation(output_path):
    print("[PPTX] Iniciando generación de presentación premium...")
    prs = Presentation()
    
    # Configurar Widescreen 16:9
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6] # Completamente vacía
    
    # -------------------------------------------------------------
    # DIAPOSITIVA 1: Portada (Estilo Impactante e Inmersivo)
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    
    # Caja de diseño neón en el borde izquierdo
    edge = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.2), Inches(7.5))
    edge.fill.solid()
    edge.fill.fore_color.rgb = COLOR_NEON_PINK
    edge.line.fill.background()
    
    # Contenedor de Título
    title_box = slide.shapes.add_textbox(Inches(1.2), Inches(2.2), Inches(11), Inches(3))
    tf = title_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_bottom = tf.margin_right = 0
    
    p1 = tf.paragraphs[0]
    p1.text = "FRAUDML: INTELIGENCIA ARTIFICIAL"
    p1.font.name = 'Segoe UI'
    p1.font.size = Pt(40)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_NEON_INDIGO
    
    p2 = tf.add_paragraph()
    p2.text = "Blindaje Predictivo en Transacciones Financieras"
    p2.font.name = 'Segoe UI'
    p2.font.size = Pt(22)
    p2.font.color.rgb = COLOR_TEXT_MAIN
    p2.space_before = Pt(10)
    
    p3 = tf.add_paragraph()
    p3.text = "Caso de Estudio: Detección y Análisis de Fraude con Machine Learning"
    p3.font.name = 'Segoe UI'
    p3.font.size = Pt(13)
    p3.font.color.rgb = COLOR_TEXT_MUTED
    p3.space_before = Pt(25)

    # Autores y Expositores
    footer_box = slide.shapes.add_textbox(Inches(1.2), Inches(5.8), Inches(11), Inches(1))
    tf_f = footer_box.text_frame
    p_f = tf_f.paragraphs[0]
    p_f.text = "Presentado por: Equipo Científico de Datos & ML Engineers\nFacultad de Ingeniería - Universidad Nacional"
    p_f.font.name = 'Segoe UI'
    p_f.font.size = Pt(11)
    p_f.font.color.rgb = COLOR_NEON_TEAL
    
    # -------------------------------------------------------------
    # DIAPOSITIVA 2: Introducción
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "Introducción")
    
    # 2 Columnas de cristal
    create_glass_card(slide, Inches(0.6), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_INDIGO)
    tb1 = slide.shapes.add_textbox(Inches(0.9), Inches(2.1), Inches(5.2), Inches(4.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "Contexto Tecnológico"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_NEON_TEAL
    p.space_after = Pt(15)
    
    bullets = [
        "Auge de la banca digital y pagos inmediatos.",
        "Aumento exponencial de ciberataques y suplantación.",
        "Los métodos tradicionales de regla dura son ineficientes e inflexibles.",
        "Necesidad de análisis en tiempo real mediante Inteligencia Artificial."
    ]
    for b in bullets:
        p_b = tf1.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(12)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(10)
        
    create_glass_card(slide, Inches(6.8), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_PINK)
    tb2 = slide.shapes.add_textbox(Inches(7.1), Inches(2.1), Inches(5.2), Inches(4.2))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p_r = tf2.paragraphs[0]
    p_r.text = "El Enfoque CRISP-ML"
    p_r.font.size = Pt(18)
    p_r.font.bold = True
    p_r.font.color.rgb = COLOR_NEON_PINK
    p_r.space_after = Pt(15)
    
    bullets2 = [
        "Metodología ágil adaptada para ciclos de vida de Machine Learning.",
        "Comprensión del negocio y alineación de metas analíticas.",
        "Ingeniería de datos robusta como cimiento (ETL).",
        "Entrenamiento, evaluación científica y despliegue del modelo en producción."
    ]
    for b in bullets2:
        p_b = tf2.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(12)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(10)

    # -------------------------------------------------------------
    # DIAPOSITIVA 3: El Problema de Negocio
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "El Problema de Negocio")
    
    # Estructura de 3 tarjetas de cristal (Impactos)
    widths = [Inches(3.8), Inches(3.8), Inches(3.8)]
    lefts = [Inches(0.6), Inches(4.7), Inches(8.8)]
    titles = ["Impacto Financiero", "Pérdida de Confianza", "Falsos Negativos"]
    border_colors = [COLOR_NEON_PINK, COLOR_NEON_INDIGO, COLOR_NEON_TEAL]
    contents = [
        "Pérdidas millonarias directas por reembolsos forzados y costos operativos de fraude no detectado a tiempo.",
        "Fuga masiva de clientes hacia competidores por debilidades percibidas en el blindaje de seguridad bancaria.",
        "La métrica más crítica en ciberseguridad. Dejar pasar una transacción fraudulenta es extremadamente costoso."
    ]
    
    for i in range(3):
        create_glass_card(slide, lefts[i], Inches(2.2), widths[i], Inches(4.2), border_colors[i])
        tb = slide.shapes.add_textbox(lefts[i] + Inches(0.2), Inches(2.5), widths[i] - Inches(0.4), Inches(3.6))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p_title = tf.paragraphs[0]
        p_title.text = titles[i]
        p_title.font.size = Pt(16)
        p_title.font.bold = True
        p_title.font.color.rgb = border_colors[i]
        p_title.space_after = Pt(15)
        
        p_txt = tf.add_paragraph()
        p_txt.text = contents[i]
        p_txt.font.size = Pt(12)
        p_txt.font.color.rgb = COLOR_TEXT_MAIN
        p_txt.space_before = Pt(10)

    # -------------------------------------------------------------
    # DIAPOSITIVA 4: Objetivos del Proyecto
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "Objetivos del Proyecto")
    
    # 2 Paneles
    create_glass_card(slide, Inches(0.6), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_TEAL)
    tb1 = slide.shapes.add_textbox(Inches(0.9), Inches(2.1), Inches(5.2), Inches(4.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "Objetivo General"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_NEON_TEAL
    p.space_after = Pt(15)
    
    p_body = tf1.add_paragraph()
    p_body.text = "Desarrollar e implementar un ecosistema analítico de Machine Learning de extremo a extremo que prediga y clasifique transacciones financieras potencialmente fraudulentas en tiempo real, maximizando la detección y reduciendo el riesgo operacional de la entidad."
    p_body.font.size = Pt(13)
    p_body.font.color.rgb = COLOR_TEXT_MAIN
    p_body.space_before = Pt(10)
    
    create_glass_card(slide, Inches(6.8), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_INDIGO)
    tb2 = slide.shapes.add_textbox(Inches(7.1), Inches(2.1), Inches(5.2), Inches(4.2))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p_r = tf2.paragraphs[0]
    p_r.text = "Metas Específicas"
    p_r.font.size = Pt(18)
    p_r.font.bold = True
    p_r.font.color.rgb = COLOR_NEON_INDIGO
    p_r.space_after = Pt(15)
    
    bullets = [
        "Estructurar un Pipeline de ETL modular y reproducible.",
        "Identificar zonas geográficas y productos de alto riesgo (EDA).",
        "Comparar científicamente Regresión Lineal vs. Random Forest.",
        "Desplegar un simulador predictivo interactivo en Streamlit."
    ]
    for b in bullets:
        p_b = tf2.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(12)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(8)

    # -------------------------------------------------------------
    # DIAPOSITIVA 5: Descripción del Dataset
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "Estructura y Dimensiones del Dataset")
    
    create_glass_card(slide, Inches(0.6), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_INDIGO)
    tb1 = slide.shapes.add_textbox(Inches(0.9), Inches(2.1), Inches(5.2), Inches(4.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    
    p = tf1.paragraphs[0]
    p.text = "Diccionario de Datos Clave"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_NEON_TEAL
    p.space_after = Pt(15)
    
    variables = [
        ("tipo_entidad", "Clasificación de la institución financiera."),
        ("codigo_entidad", "Identificador único de la entidad."),
        ("producto", "Canal financiero afectado (tarjeta, cuenta, etc.)."),
        ("departamento", "Región geográfica del reporte de queja."),
        ("cantidad_quejas_recibidas", "Volumen numérico de incidencias recibidas.")
    ]
    for name, desc in variables:
        p_v = tf1.add_paragraph()
        p_v.text = f"• {name}: {desc}"
        p_v.font.size = Pt(11)
        p_v.font.color.rgb = COLOR_TEXT_MAIN
        p_v.space_before = Pt(6)
        
    create_glass_card(slide, Inches(6.8), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_PINK)
    tb2 = slide.shapes.add_textbox(Inches(7.1), Inches(2.1), Inches(5.2), Inches(4.2))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    
    p_r = tf2.paragraphs[0]
    p_r.text = "Definición del Target: es_fraude"
    p_r.font.size = Pt(18)
    p_r.font.bold = True
    p_r.font.color.rgb = COLOR_NEON_PINK
    p_r.space_after = Pt(15)
    
    p_body = tf2.add_paragraph()
    p_body.text = "La variable objetivo se construye analíticamente a partir del motivo comercial registrado. Transacciones etiquetadas bajo 'SUPLANTACIÓN O FRAUDE' y 'Transacción no reconocida' se clasifican con valor 1 (Fraude), mientras que el resto de operaciones comunes actúan como valor 0 (Operación Normal)."
    p_body.font.size = Pt(12)
    p_body.font.color.rgb = COLOR_TEXT_MAIN
    p_body.space_before = Pt(10)

    # -------------------------------------------------------------
    # DIAPOSITIVA 6: ETL Pipeline
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "Arquitectura del Pipeline de ETL")
    
    # 3 Cajas Secuenciales (Extract -> Transform -> Load)
    lefts = [Inches(0.6), Inches(4.7), Inches(8.8)]
    titles = ["1. EXTRACT (Extracción)", "2. TRANSFORM (Transformación)", "3. LOAD (Carga)"]
    colors = [COLOR_NEON_INDIGO, COLOR_NEON_PINK, COLOR_NEON_TEAL]
    details = [
        "Lectura automatizada desde fuentes estructuradas (CSV).\nValidación de la integridad inicial de datos y tipos de columnas.",
        "Limpieza profunda:\n• Eliminación de duplicados exactos.\n• Imputación de nulos en geografía.\n• Creación del target 'es_fraude'.\n• Tratamiento de outliers (Percentil 99).",
        "Exportación estructurada en alta compresión hacia data/processed/fraude_limpio.csv listo para pipelines de ML."
    ]
    
    for i in range(3):
        create_glass_card(slide, lefts[i], Inches(2.2), Inches(3.8), Inches(4.2), colors[i])
        tb = slide.shapes.add_textbox(lefts[i] + Inches(0.2), Inches(2.5), Inches(3.4), Inches(3.6))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = titles[i]
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = colors[i]
        p.space_after = Pt(15)
        
        p_det = tf.add_paragraph()
        p_det.text = details[i]
        p_det.font.size = Pt(11)
        p_det.font.color.rgb = COLOR_TEXT_MAIN
        p_det.space_before = Pt(8)

    # -------------------------------------------------------------
    # DIAPOSITIVA 7: EDA - Class Imbalance
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "EDA: Distribución del Fraude (Desbalance)")
    
    # Izquierda: Imagen del gráfico 01
    img_path = os.path.join("images", "insights", "01_distribucion_fraude.png")
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8))
    else:
        create_glass_card(slide, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8), COLOR_NEON_PINK)
        
    # Derecha: Explicación
    create_glass_card(slide, Inches(6.8), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_TEAL)
    tb = slide.shapes.add_textbox(Inches(7.1), Inches(2.1), Inches(5.2), Inches(4.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Mapeo de Clases"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_NEON_TEAL
    p.space_after = Pt(15)
    
    bullets = [
        "Tasa de Fraude base del 18.69% en el histórico financiero.",
        "81.31% representa transacciones normales de flujo ordinario.",
        "El desbalance imposibilita la optimización tradicional basada exclusivamente en 'Accuracy'.",
        "Obliga al equipo a priorizar F1-Score y Recall en el tuning."
    ]
    for b in bullets:
        p_b = tf.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(12)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(10)

    # -------------------------------------------------------------
    # DIAPOSITIVA 8: EDA - Geographic Risk
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "EDA: Geografía del Fraude (Volumen vs. Tasa)")
    
    # Izquierda: Imagen del gráfico 05
    img_path = os.path.join("images", "insights", "05_geografia_fraude.png")
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8))
    else:
        create_glass_card(slide, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8), COLOR_NEON_PINK)
        
    # Derecha: Explicación
    create_glass_card(slide, Inches(6.8), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_INDIGO)
    tb = slide.shapes.add_textbox(Inches(7.1), Inches(2.1), Inches(5.2), Inches(4.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Insights Geográficos"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_NEON_INDIGO
    p.space_after = Pt(15)
    
    bullets = [
        "Bogotá, Antioquia y Valle del Cauca concentran el 65% del volumen absoluto por densidad mercantil.",
        "Zonas periféricas muestran tasas proporcionales de fraude significativamente mayores.",
        "Revela vulnerabilidades locales de educación digital bancaria.",
        "Justifica mapear la geografía dentro de los árboles de decisión."
    ]
    for b in bullets:
        p_b = tf.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(12)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(8)

    # -------------------------------------------------------------
    # DIAPOSITIVA 9: EDA - Top Vulnerable Products
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "EDA: Top Productos Financieros Vulnerables")
    
    # Izquierda: Imagen del gráfico 03
    img_path = os.path.join("images", "insights", "03_top_productos.png")
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8))
    else:
        create_glass_card(slide, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8), COLOR_NEON_PINK)
        
    # Derecha: Explicación
    create_glass_card(slide, Inches(6.8), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_PINK)
    tb = slide.shapes.add_textbox(Inches(7.1), Inches(2.1), Inches(5.2), Inches(4.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Canales de Alto Impacto"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_NEON_PINK
    p.space_after = Pt(15)
    
    bullets = [
        "Billeteras virtuales y Tarjetas de Crédito concentran la mayor cantidad de quejas y fraudes confirmados.",
        "El vector de ataque principal explota la inmediatez del cobro online.",
        "El producto se consolida como uno de los nodos raíz de alta ganancia de información (Gini Index) en el modelado."
    ]
    for b in bullets:
        p_b = tf.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(12)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(12)

    # -------------------------------------------------------------
    # DIAPOSITIVA 10: Machine Learning Pipeline
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "Estrategia y Pipeline de Machine Learning")
    
    # 3 Pasos
    lefts = [Inches(0.6), Inches(4.7), Inches(8.8)]
    titles = ["1. Separación Estratificada", "2. Entrenamiento Paralelo", "3. Búsqueda de Hiperparámetros"]
    colors = [COLOR_NEON_INDIGO, COLOR_NEON_PINK, COLOR_NEON_TEAL]
    details = [
        "Partición 80% entrenamiento y 20% prueba.\nUso de estratificación para garantizar la igualdad de tasa de fraude en ambos bloques.",
        "Evaluación en simultáneo:\n• Regresión Lineal (LPM)\n• Regresión Logística (Clasificador lineal)\n• Random Forest (Ensamble no lineal)",
        "Tuning de Random Forest mediante GridSearchCV sobre max_depth, n_estimators y min_samples_split optimizando F1-Score."
    ]
    
    for i in range(3):
        create_glass_card(slide, lefts[i], Inches(2.2), Inches(3.8), Inches(4.2), colors[i])
        tb = slide.shapes.add_textbox(lefts[i] + Inches(0.2), Inches(2.5), Inches(3.4), Inches(3.6))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = titles[i]
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = colors[i]
        p.space_after = Pt(15)
        
        p_det = tf.add_paragraph()
        p_det.text = details[i]
        p_det.font.size = Pt(11)
        p_det.font.color.rgb = COLOR_TEXT_MAIN
        p_det.space_before = Pt(8)

    # -------------------------------------------------------------
    # DIAPOSITIVA 11: Model A: Linear Regression
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "Modelo A: Regresión Lineal (LPM)")
    
    # Izquierda: Imagen del gráfico 06
    img_path = os.path.join("images", "insights", "06_reg_lineal_real_pred.png")
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8))
    else:
        create_glass_card(slide, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8), COLOR_NEON_PINK)
        
    # Derecha: Explicación
    create_glass_card(slide, Inches(6.8), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_TEAL)
    tb = slide.shapes.add_textbox(Inches(7.1), Inches(2.1), Inches(5.2), Inches(4.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Modelo Lineal de Probabilidad"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_NEON_TEAL
    p.space_after = Pt(15)
    
    bullets = [
        "Evaluado mediante métricas de error continuo como MAE (0.30) y RMSE (0.38).",
        "Aproxima la probabilidad de fraude de forma lineal directa.",
        "Limitaciones Teóricas Fundamentales:\n• Arroja probabilidades incoherentes (fuera de [0,1]).\n• Incapaz de modelar interacciones no lineales de variables.",
        "Arroja un Recall del 0.0% con corte standard (0.5), demostrando debilidad crítica en datos desbalanceados."
    ]
    for b in bullets:
        p_b = tf.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(11)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(8)

    # -------------------------------------------------------------
    # DIAPOSITIVA 12: Model B: Random Forest Classifier
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "Modelo B: Random Forest Classifier (Optimizado)")
    
    # Izquierda: Imagen del gráfico 08 (Matriz de Confusión)
    img_path = os.path.join("images", "insights", "08_rf_matriz_confusion.png")
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8))
    else:
        create_glass_card(slide, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8), COLOR_NEON_PINK)
        
    # Derecha: Explicación
    create_glass_card(slide, Inches(6.8), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_INDIGO)
    tb = slide.shapes.add_textbox(Inches(7.1), Inches(2.1), Inches(5.2), Inches(4.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Poder No Lineal de Ensamble"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_NEON_INDIGO
    p.space_after = Pt(15)
    
    bullets = [
        "Usa balanceo de pesos ('class_weight=balanced') para penalizar fuertemente los errores sobre la clase minoritaria.",
        "Consigue capturar efectivamente el 59.4% de los fraudes en test (Recall superior).",
        "El ensamble aleatorio de árboles disminuye la varianza evitando el sobreajuste (overfitting).",
        "Hiperparámetros óptimos: n_estimators = 100, max_depth = 8."
    ]
    for b in bullets:
        p_b = tf.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(11)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(8)

    # -------------------------------------------------------------
    # DIAPOSITIVA 13: Random Forest Diagnostic: ROC and Confusion Matrix
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "Diagnóstico Avanzado del Random Forest")
    
    # Izquierda: Imagen del gráfico 09 (ROC Curve)
    img_path = os.path.join("images", "insights", "09_rf_curva_roc.png")
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8))
    else:
        create_glass_card(slide, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8), COLOR_NEON_PINK)
        
    # Derecha: Explicación
    create_glass_card(slide, Inches(6.8), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_PINK)
    tb = slide.shapes.add_textbox(Inches(7.1), Inches(2.1), Inches(5.2), Inches(4.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Análisis del Umbral ROC-AUC"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_NEON_PINK
    p.space_after = Pt(15)
    
    bullets = [
        "El Score ROC-AUC alcanza un contundente 0.77 en el conjunto de test.",
        "Garantiza alta discriminación estadística entre fraude y operaciones ordinarias.",
        "Permite calibrar dinámicamente el umbral de decisión en producción según la tolerancia de riesgo operativo del banco.",
        "Consolida al modelo como una solución altamente apta para entornos corporativos reales."
    ]
    for b in bullets:
        p_b = tf.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(11)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(8)

    # -------------------------------------------------------------
    # DIAPOSITIVA 14: Feature Importance & Decision Tree Structure
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "Interpretación Global del Modelo de IA")
    
    # Izquierda: Imagen del gráfico 10 (Importancia Variables)
    img_path = os.path.join("images", "insights", "10_rf_importancia_variables.png")
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8))
    else:
        create_glass_card(slide, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8), COLOR_NEON_PINK)
        
    # Derecha: Explicación
    create_glass_card(slide, Inches(6.8), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_TEAL)
    tb = slide.shapes.add_textbox(Inches(7.1), Inches(2.1), Inches(5.2), Inches(4.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Variables Determinantes"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_NEON_TEAL
    p.space_after = Pt(15)
    
    bullets = [
        "El producto financiero y la geografía (departamento) representan las variables más críticas.",
        "El volumen de quejas recibidas actúa como un multiplicador del riesgo de fraude.",
        "Al demoler la 'caja negra' con Feature Importance, el negocio puede tomar acciones preventivas directas y focalizadas sobre canales específicos.",
        "Permite cumplir con regulaciones de explicabilidad de IA."
    ]
    for b in bullets:
        p_b = tf.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(11)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(8)

    # -------------------------------------------------------------
    # DIAPOSITIVA 15: Scientific Comparison Matrix
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "Comparación Científica de Modelos")
    
    # Izquierda: Imagen del gráfico 12 (Comparativa Barra)
    img_path = os.path.join("images", "insights", "12_comparativa_modelos.png")
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8))
    else:
        create_glass_card(slide, Inches(0.6), Inches(1.8), Inches(6.0), Inches(4.8), COLOR_NEON_PINK)
        
    # Derecha: Explicación
    create_glass_card(slide, Inches(6.8), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_INDIGO)
    tb = slide.shapes.add_textbox(Inches(7.1), Inches(2.1), Inches(5.2), Inches(4.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Elección Científica"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_NEON_INDIGO
    p.space_after = Pt(15)
    
    bullets = [
        "Regresión Lineal: Alta velocidad pero Recall nulo (0%), inutilizable para este desbalance.",
        "Regresión Logística: Buen Recall (64.8%) pero alto volumen de falsas alarmas (Precision 27%).",
        "Random Forest: ROC-AUC dominante (0.77) con el mejor balance general (F1-Score óptimo).",
        "Decisión: Random Forest es elegido por unanimidad como el motor del Blindaje de Seguridad."
    ]
    for b in bullets:
        p_b = tf.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(11)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(8)

    # -------------------------------------------------------------
    # DIAPOSITIVA 16: Deployment & Staging Conclusions
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(blank_layout)
    apply_background(slide)
    add_slide_header(slide, "Despliegue y Conclusiones del Proyecto")
    
    # 2 Paneles
    create_glass_card(slide, Inches(0.6), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_TEAL)
    tb1 = slide.shapes.add_textbox(Inches(0.9), Inches(2.1), Inches(5.2), Inches(4.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "Implementación del Negocio"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_NEON_TEAL
    p.space_after = Pt(15)
    
    bullets1 = [
        "Integración exitosa de los modelos serializados (.pkl) en la consola analítica Streamlit.",
        "Fácil uso del motor por analistas de riesgo mediante el simulador interactivo.",
        "Sustitución exitosa de reglas rígidas estáticas por fronteras predictivas dinámicas probabilísticas.",
        "Retorno de inversión (ROI) estimado positivo al mitigar fraudes de alto valor."
    ]
    for b in bullets1:
        p_b = tf1.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(11)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(8)
        
    create_glass_card(slide, Inches(6.8), Inches(1.8), Inches(5.8), Inches(4.8), COLOR_NEON_PINK)
    tb2 = slide.shapes.add_textbox(Inches(7.1), Inches(2.1), Inches(5.2), Inches(4.2))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p_r = tf2.paragraphs[0]
    p_r.text = "Futuras Líneas de Mejora"
    p_r.font.size = Pt(18)
    p_r.font.bold = True
    p_r.font.color.rgb = COLOR_NEON_PINK
    p_r.space_after = Pt(15)
    
    bullets2 = [
        "Implementar técnicas avanzadas de balanceo como SMOTE (Synthetic Minority Over-sampling Technique).",
        "Enriquecer el set con variables del comportamiento dinámico del cliente (montos, geolocalización, IP).",
        "Probar redes neuronales profundas (Deep Learning) y arquitecturas de Gradient Boosting (XGBoost / LightGBM).",
        "Automatizar el reentrenamiento mediante MLOps."
    ]
    for b in bullets2:
        p_b = tf2.add_paragraph()
        p_b.text = "• " + b
        p_b.font.size = Pt(11)
        p_b.font.color.rgb = COLOR_TEXT_MAIN
        p_b.space_before = Pt(8)

    # Guardar
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)
    print(f"[SUCCESS] Presentación de PowerPoint generada de manera espectacular en: {output_path}")

if __name__ == "__main__":
    OUTPUT_FILE = os.path.join("presentation", "presentacion.pptx")
    try:
        generate_presentation(OUTPUT_FILE)
        print("🎉 ¡GENERACIÓN AUTOMÁTICA DE DIAPOSITIVAS COMPLETADA! 🎉")
    except Exception as e:
        print(f"❌ Error al generar la presentación: {str(e)}")
