import streamlit as st
from models import session, Usuario
import streamlit_authenticator as stauth

# Título da página para criar conta
st.title("Criar Conta")

# Fomulário para criar conta, utilizando a função form do Streamlit para organizar os campos de entrada e o botão de envio.
form = st.form("form_criar_conta")

# Campos de entrada para o nome do usuário, email, senha e checkbox para indicar se o usuário é um administrador.
# Só um administrador pode criar uma conta.
nome_usuario = form.text_input("Nome do usuário")
email_usuario = form.text_input("Email do usuário")
senha_usuario = form.text_input("Senha do usuário", type="password") # type="password" - para ocultar a senha enquanto o usuário digita.
admin_usuario = form.checkbox("É um administrador?") # Checkbox para indicar se o usuário é um administrador.
# Botão de envio (submit) para processar o formulário e criar a conta do usuário.
botao_submit = form.form_submit_button("Enviar")

# Lógica para processar o formulário quando o botão de envio for clicado.
if botao_submit:
    # Verificar se já existe um usuário com o mesmo email no banco de dados, garantindo que não haja duplicidade de usuários.
    lista_usuarios_existentes = session.query(Usuario).filter_by(email=email_usuario).all()
    # Se já existir um usuário com o mesmo email, exibir uma mensagem de aviso usando a função write do Streamlit.
    if len(lista_usuarios_existentes) > 0:
        st.write("Já existe um usuário com esse email cadastrado!")
    # Verificar se os campos de email e senha foram preenchidos corretamente, 
    # garantindo que o email tenha pelo menos 5 caracteres e a senha tenha pelo menos 3 caracteres.
    elif len(email_usuario) < 5 or len(senha_usuario) < 3:
        st.write("Preencha o campo de email e senha corretamente!")
    # Se os dados forem válidos e não houver um usuário com o mesmo email, criar um novo usuário no banco de dados.
    else:
        # Gerar a senha criptografada para o novo usuário usando a função Hasher do módulo streamlit_authenticator.
        senha_criptografada = stauth.Hasher([senha_usuario]).generate()[0]
        # Criar um novo objeto da classe Usuario com os dados do novo usuário, incluindo o nome, email, 
        # senha criptografada e a flag admin.
        usuario = Usuario(nome=nome_usuario, 
                        senha=senha_criptografada, 
                        email=email_usuario, 
                        admin=admin_usuario)
        # Adicionar o novo usuário à sessão do banco de dados e confirmar a transação para salvar as alterações no banco de dados.
        session.add(usuario)
        session.commit()
        # Exibir uma mensagem de sucesso.
        st.write("Usuário criado")
        # Redirecionar para a página inicial (Homepage) após criar a conta, utilizando a função switch_page do Streamlit.
        st.switch_page("homepage.py")