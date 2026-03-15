import streamlit as st
from data_loader import carregar_dados
import plotly.express as px # Biblioteca para criar gráficos interativos, utilizada para criar os gráficos de indicadores.

# Chamar a função carregar_dados do módulo data_loader para obter a base de dados.
base = carregar_dados()

# Título da página de indicadores
st.title("Indicadores")

# Função para criar um card de indicador, recebendo o ícone, número, texto e a coluna onde o card será exibido.
def criar_card(icone, numero, texto, coluna_card):
    # Criar um container para o card dentro da coluna especificada, com a opção border=True para adicionar uma borda ao redor do card.
    container = coluna_card.container(border=True)
    # Criar duas colunas dentro do container do card.
    coluna_esquerda, coluna_direita = container.columns([1, 2.5])
    # Exibir o ícone do indicador na coluna esquerda e o número e texto do indicador na coluna direita.
    coluna_esquerda.image(f"imagens/{icone}") # Pasta "imagens" para armazenar os ícones dos indicadores.
    coluna_direita.write(numero)
    coluna_direita.write(texto)

# Criar três colunas para os cards de indicadores.
coluna_esquerda, coluna_meio, coluna_direita = st.columns([1, 1, 1])

# Filtrar a base de dados para obter os projetos em andamento e os projetos fechados, utilizando pandas.
base_andamento = base[base["Status"]=="Em andamento"] # Filtrar a base para obter os projetos em andamento.
base_fechados = base[base["Status"].isin(["Em andamento", "Finalizado"])] # Filtrar a base para obter os projetos fechados, considerando os status "Em andamento" e "Finalizado".

# Criar os cards de indicadores, utilizando a função criar_card para cada card, 
# passando os parâmetros correspondentes para cada indicador.
## Posicionamento dos cards: linha 1: Oportunidades, Projetos Fechados, Em andamento
criar_card(icone="oportunidades.png", 
            numero=f'{base["Código Projeto"].count():,}'.replace(',', '.'), # Separador de milhar usando ponto.
            texto="Oportunidades", 
            coluna_card=coluna_esquerda)
criar_card(icone="projetos_fechados.png", 
            numero=f'{base_fechados["Código Projeto"].count():,}'.replace(',', '.'), 
            texto="Projetos Fechados", 
            coluna_card=coluna_meio)
criar_card(icone="em_andamento.png", 
            numero=f'{base_andamento["Código Projeto"].count():,}'.replace(',', '.'), 
            texto="Em andamento", 
            coluna_card=coluna_direita)

## Posicionamento dos cards: linha 2: Total Orçado, Total Pago, Total Desconto
criar_card(icone="total_orcado.png", 
            numero=f'R$ {base["Valor Orçado"].sum():,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.'), 
            texto="Total Orçado", 
            coluna_card=coluna_esquerda)
criar_card(icone="total_pago.png", 
            numero=f'R$ {base["Valor Negociado"].sum():,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.'), 
            texto="Total Pago", 
            coluna_card=coluna_meio)
criar_card(icone="desconto.png", 
            numero=f'R$ {base["Desconto Concedido"].sum():,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.'), 
            texto="Total Desconto", 
            coluna_card=coluna_direita)


# EXIBIR O GRÁFICO DE FUNIL 

## Filtrar a base de dados para obter a contagem de projetos por status, utilizando pandas.
base_status = base.groupby("Status", as_index=False).count() # as_index=False para manter a coluna "Status" como uma coluna normal. 
## Renomear a coluna "Código Projeto" para "Contagem" para facilitar a criação do gráfico de funil.
base_status = base_status.rename(columns={"Código Projeto": "Contagem"})
## Ordenar a base de dados por status para garantir a ordem correta no gráfico de funil.
base_status = base_status.sort_values(by="Contagem", ascending=False) 

## Criar o gráfico de funil utilizando Plotly Express.
grafico_funil = px.funnel(base_status, x="Contagem", y="Status", title="Distribuição de Projetos por Status")

## Exibir o gráfico de funil, ajustando a largura do gráfico para ocupar todo o espaço disponível no container.
st.plotly_chart(grafico_funil, use_container_width=True) 

# # Exibir a tabela com os primeiros 15 registros da base de dados.
# st.write("### Tabela de Projetos")
# st.table(base.head(15))