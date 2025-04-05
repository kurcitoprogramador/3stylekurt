import streamlit as st
import pandas as pd

st.set_page_config(page_title="Algoritmos Cubo Rubik", layout="centered")

# Título de la app
st.title("📘 Algoritmos de Cubo Rubik")

# Subir archivo Excel
archivo = st.file_uploader("Sube el archivo Excel con los algoritmos:", type=["xlsx"])

if archivo:
    # Mostrar opciones de hoja si hay más de una
    try:
        hojas = pd.ExcelFile(archivo).sheet_names
        hoja_seleccionada = st.selectbox("Selecciona la hoja que quieres ver:", hojas)
        
        df = pd.read_excel(archivo, sheet_name=hoja_seleccionada)

        st.subheader(f"📄 Algoritmos - {hoja_seleccionada}")
        st.dataframe(df)

        # Filtrar por caso específico si hay columna 'Nombre' o similar
        columnas = df.columns.tolist()
        columna_busqueda = st.selectbox("Selecciona columna para buscar:", columnas)

        texto_busqueda = st.text_input("Buscar algoritmo por nombre o parte del texto:")

        if texto_busqueda:
            resultados = df[df[columna_busqueda].astype(str).str.contains(texto_busqueda, case=False)]
            st.write("🔍 Resultados encontrados:", len(resultados))
            st.dataframe(resultados)

    except Exception as e:
        st.error(f"⚠️ Error al leer el archivo: {e}")
else:
    st.info("Por favor, sube un archivo Excel para comenzar.")
