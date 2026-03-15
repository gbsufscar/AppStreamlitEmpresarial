# Código auxiliar para criar um usuário administrador na tabela 'usuarios' do banco de dados.

# Importar a classe Usuario do módulo models para criar um novo usuário administrador.
from models import Usuario, session
import streamlit_authenticator as stauth

# Gerar a senha criptografada para o usuário administrador usando a função Hasher do módulo streamlit_authenticator.
senha_criptografada = stauth.Hasher(["000000"]).generate()[0] # Gerar a senha criptografada para o usuário administrador.

# Criar um novo objeto da classe Usuario com os dados do usuário administrador, incluindo o nome, email, senha criptografada e a flag admin definida como True.
novo_usuario = Usuario(nome="Bernardo_comum", 
                    email="bernardo_comum@hotmail.com", 
                    senha=senha_criptografada, 
                    admin=False)

# Adicionar o novo usuário administrador à sessão do banco de dados 
# e confirmar a transação para salvar as alterações no banco de dados.
session.add(novo_usuario)

# Confirmar a transação para salvar as alterações no banco de dados, 
# garantindo que o novo usuário administrador seja persistido na tabela 'usuarios'.
session.commit()