# Banco de Dados utilizando SQL Alchemy
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base, create_session, declarative_base, sessionmaker

# Configuração do banco em SQLite.
db = create_engine("sqlite:///database/meubanco.db", echo=True) # echo=True para mostrar as consultas SQL no console.

# Instancia da Classe Session para criar sessões de banco de dados e realizar operações de CRUD (Create, Read, Update, Delete).
Session = sessionmaker(bind=db)
# Criar uma sessão para interagir com o banco de dados.
session = Session()

# Instancia da classe Base para definir as classes de modelo que representam as tabelas do banco de dados.
Base = declarative_base()

# Definição da classe Usuario, que representa a tabela 'usuarios' no banco de dados.
class Usuario(Base):
    # Define o nome da tabela no banco de dados para esta classe de modelo.
    __tablename__ = "usuarios"  # Nome da tabela no banco de dados.
    # Definição das colunas da tabela 'usuarios' com seus respectivos tipos e restrições.
    id = Column("id", Integer, primary_key=True, autoincrement=True)  # Coluna 'id' como chave primária.
    nome = Column("nome", String, nullable=False)   # Coluna 'nome' do tipo string, não pode ser nula.
    email = Column("email", String, unique=True, nullable=False)  # Coluna 'email' do tipo string, deve ser única e não pode ser nula.
    senha = Column("senha", String, nullable=False)  # Coluna 'senha' do tipo string, não pode ser nula.
    admin = Column("admin", Boolean, default=True)   # Coluna 'admin' do tipo booleano, com valor padrão True.
    
    # Método construtor para inicializar os atributos da classe Usuario.
    def __init__(self, nome, email, senha, admin=False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.admin = admin


## Depois de todas as tabelas serem definidas, é necessário criar as tabelas no banco de dados. 
## O método 'create_all' do objeto 'Base.metadata' é chamado, passando o objeto 'db' como argumento 
## para criar as tabelas com base nas classes de modelo definidas.

# Criar as tabelas no banco de dados com base nas classes de modelo definidas.
Base.metadata.create_all(db)