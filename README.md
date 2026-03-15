# AppStreamlitEmpresarial

Aplicação web em **Streamlit** do curso da Hashtag para gestão e visualização de projetos empresariais, com:

- autenticação de usuários
- controle de acesso por perfil (admin/comum)
- dashboards com filtros
- indicadores com cards e gráficos
- persistência de usuários em **SQLite**

Página do curso:
https://portalhashtag.com/aulas/1726072810998x645899088923845600

---

## 📌 Visão geral

O projeto foi construído para acompanhar oportunidades e projetos com foco em análise de:

- volume de projetos
- status (ex.: em andamento/finalizado)
- valores orçados, negociados e descontos
- evolução mensal por gráficos

A base principal é carregada de uma planilha Excel (`Base.xlsx`) e os usuários ficam em um banco SQLite (`database/meubanco.db`).

---

## 🧱 Arquitetura da aplicação

### Camadas principais

1. **Interface e páginas (Streamlit)**
   - `main.py`: autenticação + navegação principal
   - `homepage.py`: página inicial
   - `dashboard.py`: análises e gráficos com filtros
   - `indicadores.py`: cards de indicadores e funil
   - `criar_conta.py`: criação de usuários (menu admin)

2. **Dados analíticos**
   - `data_loader.py`: leitura da planilha Excel com cache (`@st.cache_data`)

3. **Persistência e autenticação**
   - `models.py`: modelo `Usuario` via SQLAlchemy
   - `streamlit-authenticator`: login e hash de senha

4. **Base de dados local**
   - SQLite em `database/meubanco.db`

---

## 🚀 Funcionalidades implementadas

- Login com cookie de sessão (30 dias)
- Autenticação de credenciais armazenadas no banco
- Navegação condicional por perfil:
  - **Admin**: Home, Dashboards, Sair, Criar Conta
  - **Usuário comum**: Home, Dashboards, Sair
- Dashboard com filtros por:
  - Setor
  - Status
  - Ano (no gráfico mensal)
- Gráficos:
  - Área (evolução do valor negociado)
  - Barras (comparação valor orçado vs negociado por mês)
  - Funil por status (indicadores)
- Métricas formatadas em padrão brasileiro (`R$ 1.234,56`)

---

## 🛠️ Tecnologias utilizadas

- **Python 3.13** (ambiente local do projeto)
- **Streamlit 1.37.1**
- **Pandas 2.2.3**
- **Plotly 5.23.0**
- **SQLAlchemy 2.0.32**
- **streamlit-authenticator 0.3.3**
- **OpenPyXL** (leitura de Excel)

Dependências completas em `requirements.txt`.

---

## 📂 Estrutura do projeto

```text
AppStreamlitEmpresarial/
├── main.py                  # Entrada da aplicação (login + navegação)
├── homepage.py              # Página inicial
├── dashboard.py             # Dashboard analítico principal
├── indicadores.py           # Cards de indicadores e funil
├── criar_conta.py           # Criação de usuários (admin)
├── criar_admin.py           # Script auxiliar para inserção manual de usuário
├── data_loader.py           # Carregamento da planilha Base.xlsx
├── models.py                # Modelo ORM e sessão de banco
├── Base.xlsx                # Fonte de dados analíticos
├── database/
│   └── meubanco.db          # Banco SQLite local
├── imagens/                 # Ícones e imagem da home
├── .streamlit/
│   └── config.toml          # Configuração do tema Streamlit
├── requirements.txt
├── .gitignore
└── README.md
```

> Pastas e arquivos ignorados no Git via `.gitignore`: ambiente virtual, `code_snaps/`, `pasta_transferencia/`, `testes.ipynb`, caches, logs e segredos.

---

## ✅ Pré-requisitos

- Python 3.10+ (recomendado: versão compatível com seu ambiente atual)
- pip
- Git (opcional, para versionamento)

---

## ▶️ Como executar localmente

### 1) Clonar o repositório

```bash
git clone <URL_DO_SEU_REPOSITORIO>
cd AppStreamlitEmpresarial
```

### 2) Criar e ativar ambiente virtual

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3) Instalar dependências

```bash
pip install -r requirements.txt
```

### 4) Rodar a aplicação

```bash
streamlit run main.py
```

A aplicação abrirá no navegador (normalmente em `http://localhost:8501`).

---

## 🔐 Usuários e autenticação

- Usuários são armazenados na tabela `usuarios` do SQLite.
- Senhas são hashadas com `streamlit-authenticator`.
- O login é feito em `main.py`, que monta o menu com base no perfil `admin`.

### Criar usuário pela interface

- Faça login com usuário admin.
- Acesse menu **Conta → Criar Conta**.

### Script auxiliar (`criar_admin.py`)

O arquivo permite inserir um usuário diretamente no banco. Use com cuidado para não duplicar email.

---

## 📊 Requisitos da base de dados analítica (`Base.xlsx`)

Pelos usos atuais do código, a planilha deve conter, no mínimo, as colunas:

- `Código Projeto`
- `Setor`
- `Status`
- `Data Chegada` (tipo data)
- `Valor Orçado` (numérico)
- `Valor Negociado` (numérico)
- `Desconto Concedido` (numérico)

> Se `Data Chegada` não estiver como data válida, agrupamentos mensais podem falhar.

---

## 🧪 Qualidade e testes

Atualmente não há suíte automatizada de testes (pytest/unittest) no projeto.

Sugestões para evolução:

- adicionar testes unitários para regras de formatação e filtros
- adicionar validações de schema da planilha
- adicionar lint/format (ex.: Ruff + Black)

---

## 🔒 Boas práticas de segurança

- Não versionar segredos (`.env`, `.streamlit/secrets.toml`)
- Evitar chaves sensíveis hardcoded em produção
- Revisar política de cookies e autenticação para ambiente público
- Nunca subir banco com dados sensíveis reais

---

## 🗺️ Roadmap sugerido

- [ ] filtro de ano aplicado também ao gráfico de área
- [ ] paginação e busca nas tabelas
- [ ] exportação de relatórios (CSV/Excel)
- [ ] tela de administração de usuários (listar/editar/remover)
- [ ] testes automatizados e CI

---

## 🤝 Contribuição

1. Faça um fork
2. Crie uma branch (`feature/minha-melhoria`)
3. Commit suas alterações
4. Abra um Pull Request

---

## 📝 Licença

Defina a licença conforme o objetivo do projeto (ex.: MIT).

Se ainda não houver arquivo de licença, crie um `LICENSE` antes da publicação pública no GitHub.

---

## 👤 Gustavo Bernardo da Silva

Projeto desenvolvido no contexto de estudos e prática com Streamlit, análise de dados e autenticação com SQLite/SQLAlchemy.
