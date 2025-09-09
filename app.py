import pandas as pd
import streamlit as st


url = "https://github.com/juliandariogiraldoocampo/ia_taltech/raw/refs/heads/main/fiscalia/datos_generales_ficticios.csv"
df = pd.read_csv(url, sep=';', encoding ='utf-8')
#st.title('DATOS GENERALES FICTICIOS')
#st.dataframe(df)

st.set_page_config(page_title="Dashboard de Delitos - Fiscalia", layout="centered")
st.header("Dashboard de Delitos - Fiscalia")
st.dataframe(df)



st.markdown(f"<h3>Municipio con mas delitos: {max_municipio}</h3>", unsafe_allow_html=True)
st.markdown(f"<h3>Cantidad de Delitos: {max_cantidad_municipio}</h3>", unsafe_allow_html=True)

st.subheader("Tipo de Delito")
delitos = df['DELITO'].value_counts()
st.bar_chart(delitos)