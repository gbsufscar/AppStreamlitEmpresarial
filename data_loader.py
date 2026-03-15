import streamlit as st
import pandas as pd

# Função para carregar os dados, utilizando o decorator @st.cache_data para armazenar em cache os dados carregados, 
# evitando recarregamentos desnecessários e melhorando a performance da aplicação.
@st.cache_data
def carregar_dados():
    tabela = pd.read_excel("Base.xlsx")
    return tabela

