import streamlit as st
from data_loader import carregar_dados
import plotly.express as px # Biblioteca para criar gráficos interativos.
import plotly.graph_objects as go # Biblioteca para criar gráficos interativos, utilizada para criar o gráfico de funil.

# Chamar a função carregar_dados do módulo data_loader para obter a base de dados.
base = carregar_dados()

# Criar três colunas para dividir o dashboard em três partes.
coluna_esquerda, coluna_meio, coluna_direita = st.columns([1, 1, 1]) 

# # Criar um selectbox para selecionar o setor, utilizando os valores únicos da coluna "Setor" da base de dados.
setor = coluna_esquerda.selectbox(label="Setor", 
                                options=list(base["Setor"].unique())) 
# Criar um selectbox para selecionar o status, utilizando os valores únicos da coluna "Status" da base de dados.
status = coluna_meio.selectbox(label="Status", 
                            options=list(base["Status"].unique())) 

# Filtrar a base de dados com base nos valores selecionados nos selectboxes de setor e status, utilizando pandas.
base = base[(base["Setor"]==setor) & (base["Status"]==status)] # Condições entre parênteses para garantir a precedência.

# Agrupar a base de dados por mês, utilizando a função groupby do pandas, e somar os valores de cada mês.
base_mensal = base.groupby(base["Data Chegada"].dt.to_period("M")).sum(numeric_only=True).reset_index()
# Converter a coluna "Data Chegada" para o formato de data, utilizando a função to_timestamp do pandas.
base_mensal["Data Chegada"] = base_mensal["Data Chegada"].dt.to_timestamp() 

# Criar um container para exibir a tabela filtrada.
container = st.container(border=True) 

# Exibir a tabela filtrada dentro do container, utilizando a função table do Streamlit.
with container:  # with é usado para criar um contexto para o container.

    # Gráfico de área - Posição superior.
    st.write("### Total de projetos por mês") # Markdown.
    grafico_area = px.area(data_frame=base_mensal, 
                        x="Data Chegada", 
                        y="Valor Negociado") 
    st.plotly_chart(grafico_area) 

    # PARTE EXIBIÇÃO GRÁFICO DE COLUNAS - Posição dividida em duas colunas.
    
    # Criar duas colunas dentro do container para exibir os gráficos lado a lado.
    coluna_esquerda, coluna_direita = st.columns([3, 1]) 
    
    # Título para o gráfico de colunas.
    coluna_esquerda.write("#### Comparação entre o valor negociado e o valor orçado") # Markdown.
    
    # Filtro de ano para o gráfico de barras em base mensal.
    ## Extrair o ano da coluna "Data Chegada" e criar uma nova coluna "Ano" na base de dados mensal. 
    base_mensal["Ano"] = base_mensal["Data Chegada"].dt.year
    ## Lista de anos únicos da coluna "Ano" da base de dados mensal.
    lista_anos = list(base_mensal["Ano"].unique())
    ## Selecionador de ano
    ano_selecionado = coluna_direita.selectbox(label="Selecione o ano", 
                                            options=lista_anos)
    
    # Filtrar a base de dados mensal para o ano selecionado, utilizando pandas, e ordenar por data de chegada.
    base_mensal_filtrada = base_mensal[base_mensal["Ano"] == ano_selecionado].sort_values("Data Chegada")
    
    # Exibir os cards em novas duas colunas dentro do container, utilizando a função columns do Streamlit.
    coluna_esquerda, coluna_direita = st.columns([1, 1]) # Dividir o container em duas colunas, com proporção 1:1.
    
    # Função utilitária para formatar os números em formato de moeda brasileira (R$) 
    # com separador de milhar e decimal.
    def formatar_moeda_br(valor):
        return f'R$ {valor:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    
    # Calcular o valor orçado e o valor negociado para o ano selecionado.
    valor_orcado = base_mensal_filtrada["Valor Orçado"].sum()
    valor_negociado = base_mensal_filtrada["Valor Negociado"].sum()

    # Exibir os cards de valor orçado e valor negociado, utilizando a função metric do Streamlit e 
    # exibir os valores formatados como moeda brasileira.
    coluna_esquerda.metric(label="Valor Orçado", 
                        value=formatar_moeda_br(valor_orcado))
    coluna_direita.metric(label="Valor Negociado", 
                        value=formatar_moeda_br(valor_negociado))
    
    # Criar um gráfico de barras (Orçado vs Negociado) para cada ano.
    ## Criar um gráfico de barras utilizando Plotly Graph Objects.
    grafico_barras = go.Figure(data=[                                           # Lista com os dados para os gráficos de barras.
                                        go.Bar(name="Valor Orçado", 
                                            x=base_mensal_filtrada["Data Chegada"], 
                                            y=base_mensal_filtrada["Valor Orçado"],
                                            text="Orçado"),
                                        go.Bar(name="Valor Negociado", 
                                            x=base_mensal_filtrada["Data Chegada"], 
                                            y=base_mensal_filtrada["Valor Negociado"],
                                            text="Negociado")
                                    ])
    ## Configurar o layout do gráfico de barras, definindo o título, os rótulos dos eixos e a posição da legenda.
    grafico_barras.update_layout(title="Comparação entre o valor negociado e o valor orçado por mês",
                                xaxis_title="Mês",
                                yaxis_title="Valor",
                                legend_title="Legenda",
                                barmode="group")
    
    ## Exibir o gráfico de barras no Streamlit.  
    st.plotly_chart(grafico_barras)
    
    # Exibir as primeiras linhas da base filtrada como uma tabela, utilizando a função table do Streamlit.
    st.write("#### Detalhamento dos projetos por mês") # Markdown.
    st.table(base_mensal_filtrada.head(10))
    