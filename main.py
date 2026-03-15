
# Importar Bibliotecas
import streamlit as st
import pandas as pd
import streamlit_authenticator as stauth # Autenticação do Streamlit.
from models import Usuario, session # Importar a classe Usuario e a sessão do banco de dados do módulo models.py

# Buscar os usuários do banco de dados e armazenar em uma lista de dicionários, 
# onde cada dicionário representa um usuário com suas credenciais.
lista_usuarios = session.query(Usuario).all() # Consultar todos os usuários da tabela 'usuarios'.

# Criar uma lista de dicionários com as credenciais dos usuários, 
# onde cada dicionário contém o nome, email e senha criptografada do usuário.
credenciais = {"usernames": {usuario.email: {"name": usuario.nome, "password": usuario.senha} for usuario in lista_usuarios}}

# Criar um objeto de autenticação usando as credenciais definidas, com um nome de cookie 
# e uma chave secreta para segurança, e definir a duração do cookie para 30 dias
authenticator = stauth.Authenticate(credenciais, 
                                    cookie_name="credenciais_hashco", 
                                    cookie_key="fsyfus%$67fs76AH7",  # Chave secreta para segurança do cookie, que deve ser mantida em segredo.
                                    cookie_expiry_days=30)

# Função para autenticar o usuário, que retorna o nome e username.
def autenticar_usuario(authenticator):
    # Desempacotar os valores retornados pela função de login do autenticador.
    # Nota: status_autenticacao pode ser True, False ou None.
    nome, status_autenticacao, username = authenticator.login() 
    # Verificar o status da autenticação e retornar os dados do usuário
    if status_autenticacao:
        print("Autenticação bem-sucedida!")
        return {"nome": nome, "username": username}
    elif status_autenticacao == False:
        # Mensagem de erro do Streamlit.
        st.error("Combinação de usuário e senha inválidas!")
    else:
        # Mensagem de erro do Streamlit.
        st.error("Preencha o formulário para fazer login!")

# Função para realizar o logout do usuário, que chama o método de logout do autenticador.
# Criar automaticamente um botão de logout.
def logout():
    authenticator.logout()

# Autenticar o usuário (abre a tela de login) e armazenar os dados do usuário autenticado na variável 'dados_usuario'.
dados_usuario = autenticar_usuario(authenticator)

# Se o usuário for autenticado com sucesso, carregar os dados da planilha Excel e exibir as informações na interface do Streamlit
if dados_usuario:
    # EXIBIÇÃO DE TELAS DE NAVEGAÇÃO PARA USUÁRIOS AUTENTICADOS
    # Obter o email do usuário autenticado a partir dos dados do usuário.
    email_usuario = dados_usuario["username"] 
    # Consultar o banco de dados para obter o objeto do usuário correspondente ao email do usuário autenticado.
    usuario = session.query(Usuario).filter_by(email=email_usuario).first() 

# Se o usuário for um administrador, exibir as opções de menu para administradores.
    if usuario.admin: 
        # Estrutura de navegação usando st.navigation.
        pg = st.navigation(
            {
            "Home":         [st.Page(page="homepage.py",    # page - pode ser uma função ou um arquivo Python.
                                    title="Hash&Co")],
            
            "Dashboards":   [st.Page(page="dashboard.py", 
                                    title="Dashboard"), 
                            st.Page(page="indicadores.py", 
                                    title="Indicadores")],
            
            "Conta":        [st.Page(page=logout,           # page - nesse caso, é a função de logout definida anteriormente.
                                    title="Sair"), 
                            st.Page(page="criar_conta.py", 
                                    title="Criar Conta")]
            }
        )
    # Se o usuário não for um administrador, exibir as opções de menu para usuários comuns. 
    else:
        pg = st.navigation(
        {
        "Home":         [st.Page(page="homepage.py",    # page - pode ser uma função ou um arquivo Python.
                                title="Hash&Co")],
        
        "Dashboards":   [st.Page(page="dashboard.py", 
                                title="Dashboard"), 
                        st.Page(page="indicadores.py", 
                                title="Indicadores")],
        
        "Conta":        [st.Page(page=logout,           # page - nesse caso, é a função de logout definida anteriormente.
                                title="Sair"), ]
        }
    )

    # Executar o menu de navegação para exibir as páginas correspondentes às opções selecionadas pelo usuário.
    pg.run() 
    