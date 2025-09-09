import pandas as pd
import streamlit as st


url = "https://github.com/juliandariogiraldoocampo/ia_taltech/raw/refs/heads/main/fiscalia/datos_generales_ficticios.csv"
df = pd.read_csv(url, sep=';', encoding ='utf-8')

st.dataframe(df)