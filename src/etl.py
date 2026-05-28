#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Módulo: etl.py
Descripción: Pipeline modular de Extracción, Transformación y Carga (ETL) 
             para el Ecosistema de Detección de Fraude.
Metodología: CRISP-ML (Preparación de Datos)
"""

import os
import pandas as pd
import numpy as np
import sys

# Asegurar codificación utf-8 si es necesario
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

def extract_data(filepath):
    """
    EXTRACT: Carga el dataset original y valida su integridad básica.
    """
    print("=== FASE 1: EXTRACCION (EXTRACT) ===")
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Error: No se encontro el archivo en {filepath}")
    
    # Lectura del dataset
    df = pd.read_csv(filepath, encoding='utf-8')
    print(f"[SUCCESS] Dataset cargado con exito desde: {filepath}")
    print(f"[SUCCESS] Registros iniciales: {df.shape[0]} | Columnas: {df.shape[1]}")
    
    # Verificación de integridad básica
    print("\n[Validacion de Integridad]")
    print(f"- Columnas encontradas: {list(df.columns)}")
    print(f"- Tipos de datos iniciales:\n{df.dtypes}\n")
    
    return df

def transform_data(df):
    """
    TRANSFORM: Realiza la limpieza profunda, feature engineering,
               manejo de nulos, tratamiento de duplicados y outliers.
    """
    print("=== FASE 2: TRANSFORMACION (TRANSFORM) ===")
    df_clean = df.copy()
    
    # 1. Eliminación de Duplicados
    duplicados = df_clean.duplicated().sum()
    if duplicados > 0:
        df_clean = df_clean.drop_duplicates()
        print(f"[SUCCESS] Se eliminaron {duplicados} registros duplicados exactos.")
    else:
        print("[INFO] No se encontraron registros duplicados exactos.")
        
    # 2. Manejo de Valores Nulos
    nulos_antes = df_clean.isnull().sum().sum()
    print(f"\n- Cantidad total de valores nulos antes: {nulos_antes}")
    # Eliminamos filas donde departamento o municipio sean nulos (críticos para segmentación)
    antes = len(df_clean)
    df_clean = df_clean.dropna(subset=['departamento', 'municipio'])
    eliminados_nulos = antes - len(df_clean)
    print(f"[SUCCESS] Filas eliminadas por departamento/municipio nulos: {eliminados_nulos}")
    
    # Para otras columnas que pudieran tener nulos, imputamos valores por defecto seguros
    for col in df_clean.columns:
        if df_clean[col].isnull().sum() > 0:
            if df_clean[col].dtype == 'object':
                df_clean[col] = df_clean[col].fillna('NO REPORTADO')
            else:
                df_clean[col] = df_clean[col].fillna(0)
    print("[SUCCESS] Limpieza e imputacion de nulos completada.")

    # 3. Definición de la Variable Objetivo (Feature Engineering)
    # Consideramos fraude los motivos 'SUPLANTACIÓN O FRAUDE' y 'Transacción no reconocida'
    motivos_criticos = ['SUPLANTACIÓN O FRAUDE', 'Transacción no reconocida']
    df_clean['es_fraude'] = df_clean['motivo'].apply(lambda x: 1 if str(x).strip() in motivos_criticos else 0)
    print(f"\n- Variable Objetivo 'es_fraude' creada:")
    print(df_clean['es_fraude'].value_counts())
    print(f"- Tasa de Fraude en el dataset: {(df_clean['es_fraude'].mean()*100):.2f}%")

    # 4. Detección y Tratamiento de Outliers (cantidad_quejas_recibidas)
    print("\n[Tratamiento de Outliers en Cantidad de Quejas]")
    p99 = df_clean['cantidad_quejas_recibidas'].quantile(0.99)
    print(f"- Percentil 99 de quejas recibidas: {p99}")
    outliers = df_clean[df_clean['cantidad_quejas_recibidas'] > p99]
    print(f"- Registros con volumen extremo (> p99): {len(outliers)}")
    
    # Decidimos truncar (capping) en el percentil 99 en lugar de borrar, para no perder fraudes masivos
    df_clean['cantidad_quejas_recibidas'] = np.where(
        df_clean['cantidad_quejas_recibidas'] > p99, 
        p99, 
        df_clean['cantidad_quejas_recibidas']
    )
    print("[SUCCESS] Tratamiento de outliers completado mediante tecnica de Capping en Percentil 99.")

    # 5. Selección de características relevantes para el modelado
    columnas_modelo = [
        'tipo_entidad', 
        'codigo_entidad', 
        'instancia_recepcion', 
        'producto', 
        'departamento', 
        'cantidad_quejas_recibidas', 
        'es_fraude'
    ]
    df_final = df_clean[columnas_modelo]
    print(f"\n[SUCCESS] Seleccion de caracteristicas completada. Columnas finales: {list(df_final.columns)}")
    print(f"[SUCCESS] Dimensiones finales del dataset procesado: {df_final.shape}")
    
    return df_final

def load_data(df, target_path):
    """
    LOAD: Guarda el dataset procesado y limpio en el destino especificado.
    """
    print("=== FASE 3: CARGA (LOAD) ===")
    # Asegurar que el directorio de destino exista
    directory = os.path.dirname(target_path)
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)
        
    df.to_csv(target_path, index=False, encoding='utf-8')
    print(f"[SUCCESS] Dataset limpio exportado exitosamente a: {target_path}")
    print("==========================================\n")

if __name__ == "__main__":
    # Definición de rutas relativas
    RAW_PATH = os.path.join("data", "raw", "fraude.csv")
    PROCESSED_PATH = os.path.join("data", "processed", "fraude_limpio.csv")
    
    try:
        # Ejecución del pipeline modular
        df_raw = extract_data(RAW_PATH)
        df_transformed = transform_data(df_raw)
        load_data(df_transformed, PROCESSED_PATH)
        print("[SUCCESS] ETL completado con exito!")
    except Exception as e:
        print(f"[ERROR] Error critico en el proceso ETL: {str(e)}")
