import streamlit as st

# containers
# columns

# ESTRUTURA DE CONTAINER - COLUNAS - CONTAINER
# A função st.columns é usada para criar duas colunas na página, 
# em que a primeira coluna (coluna_esquerda) ocupa 1 parte do espaço disponível 
# e a segunda coluna (coluna_direita) ocupa 1.5 partes do espaço disponível, 
# criando uma proporção de 1:1.5 entre as colunas.

coluna_esquerda, coluna_direita = st.columns([1, 1.5]) # Proporção de 1:1.5 entre as colunas.

# Informações da Seção
# A função st.session_state é usada para armazenar informações da sessão do usuário,
# como o status de autenticação, o nome do usuário e o email do usuário.
secao_usuario = st.session_state
if "username" not in secao_usuario:
    secao_usuario["username"] = None # Inicializar a chave "username" com None se ela não existir na sessão.
if "name" not in secao_usuario:
    secao_usuario["name"] = None # Inicializar a chave "name" com None se ela não existir na sessão.
if "email" not in secao_usuario:
    secao_usuario["email"] = None # Inicializar a chave "email" com None se ela não existir na sessão.
    
# Imprimir as informações da sessão do usuário no console para depuração.
print("Informações da sessão do usuário:", secao_usuario) 

# CONTEÚDO DA COLUNA ESQUERDA
coluna_esquerda.title("Hash&Co")
# A função write é usada para exibir um texto de boas-vindas.
coluna_esquerda.write(f"#### Bem vindo, {secao_usuario.name}!") # markdown
# A função button é usada para criar dois botões na coluna esquerda.
botao_dashboards = coluna_esquerda.button("Dashboard Projetos")
botao_indicadores = coluna_esquerda.button("Principais Indicadores")
# A lógica para processar os botões, redirecionando para a página correspondente. 
if botao_dashboards:
    st.switch_page("dashboard.py")
if botao_indicadores:
    st.switch_page("indicadores.py")

# CONTEÚDO DA COLUNA DIREITA (IMAGEM)
# A função container é usada para criar um container dentro da coluna direita, 
# com a opção border=True para adicionar uma borda ao redor do container.
container = coluna_direita.container(border=True) # O container está dentro da coluna direita, com borda ao redor do container.
# A função image é usada para exibir uma imagem dentro do container da coluna direita.
container.image("imagens/time-comunidade.webp")