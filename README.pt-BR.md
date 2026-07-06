**# 🚀 Basic Pipeline ETL

Um pipeline de **ETL (Extract, Transform, Load)** desenvolvido em Python que realiza a extração de cotações financeiras de uma API pública, transforma os dados utilizando **Pandas** e os carrega em um banco de dados **PostgreSQL** executado em um container **Docker**.

O projeto foi desenvolvido com o objetivo de praticar conceitos fundamentais de Engenharia de Dados, como consumo de APIs, transformação de dados, persistência em banco relacional, uso de variáveis de ambiente e containerização com Docker.

---

## 📚 Índice

* [Visão Geral](#-visão-geral)
* [Arquitetura](#-arquitetura)
* [Tecnologias Utilizadas](#-tecnologias-utilizadas)
* [Estrutura do Projeto](#-estrutura-do-projeto)
* [Fluxo do Pipeline](#-fluxo-do-pipeline)
* [Como Executar](#-como-executar)
* [Variáveis de Ambiente](#-variáveis-de-ambiente)
* [Banco de Dados](#-banco-de-dados)
* [Transformações Realizadas](#-transformações-realizadas)
* [Melhorias Futuras](#-melhorias-futuras)

---

# 📖 Visão Geral

Este projeto implementa um pipeline ETL dividido em três etapas:

### 🔹 Extract

Os dados são obtidos através da API pública da AwesomeAPI utilizando a biblioteca `requests`.

API utilizada:

https://economia.awesomeapi.com.br/

---

### 🔹 Transform

Após a extração, os dados são transformados utilizando o Pandas:

* Conversão da resposta JSON em DataFrame
* Renomeação das colunas
* Conversão de tipos numéricos
* Conversão de datas
* Organização dos dados para persistência

---

### 🔹 Load

Os dados tratados são enviados para uma tabela PostgreSQL utilizando SQLAlchemy.

O banco de dados é executado em um container Docker configurado através do Docker Compose.

---

# 🏗 Arquitetura

```text
                    AwesomeAPI
                         │
                         ▼
                  requests (Extract)
                         │
                         ▼
                pandas (Transform)
                         │
                         ▼
                 SQLAlchemy
                         │
                         ▼
          PostgreSQL (Docker Container)
```

---

# 🛠 Tecnologias Utilizadas

* Python 3
* Pandas
* Requests
* SQLAlchemy
* psycopg2
* PostgreSQL
* Docker
* Docker Compose
* python-dotenv

---

# 📂 Estrutura do Projeto

```text
basic-pipeline-etl/
│
├── main.py
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# 🔄 Fluxo do Pipeline

```text
API Pública
      │
      ▼
Extração (requests)
      │
      ▼
Resposta JSON
      │
      ▼
Transformação (Pandas)
      │
      ▼
Carga (SQLAlchemy)
      │
      ▼
PostgreSQL (Docker)
```

---

# ⚙ Como Executar

## 1. Clone o repositório

```bash
git clone https://github.com/Adeiltonkali/Basic-Pipeline-ETL.git

cd Basic-Pipeline-ETL
```

---

## 2. Crie um ambiente virtual

### Linux/macOS

```bash
python -m venv .venv

source .venv/bin/activate
```

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

---

## 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

## 4. Configure as variáveis de ambiente

Crie um arquivo chamado `.env` na raiz do projeto utilizando o `.env.example` como modelo.

Exemplo:

```env
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_NAME=etl_db
DB_HOST=localhost
DB_PORT=5433
```

---

## 5. Inicie o PostgreSQL

```bash
docker compose up -d
```

Verifique se o container está em execução:

```bash
docker ps
```

---

## 6. Execute o pipeline

```bash
python main.py
```

Caso a execução seja bem-sucedida, o terminal exibirá mensagens semelhantes a:

```text
INFO - Buscando cotações na AwesomeAPI...
INFO - 3 linhas inseridas na tabela cotacoes
```

---

# 🌱 Variáveis de Ambiente

| Variável    | Descrição              |
| ----------- | ---------------------- |
| DB_USER     | Usuário do PostgreSQL  |
| DB_PASSWORD | Senha do PostgreSQL    |
| DB_NAME     | Nome do banco de dados |
| DB_HOST     | Endereço do banco      |
| DB_PORT     | Porta utilizada        |

---

# 🗄 Banco de Dados

Durante a execução, o projeto cria automaticamente a tabela:

```text
cotacoes
```

Para visualizar os dados:

```sql
SELECT * FROM cotacoes;
```

As principais colunas armazenadas são:

* par_moeda
* moeda_origem
* moeda_destino
* nome_par
* preco_maximo
* preco_minimo
* preco_compra
* preco_venda
* variacao_nominal
* variacao_porcentagem
* timestamp_unix
* create_date

---

# 🔧 Transformações Realizadas

Durante a etapa de transformação são executadas as seguintes operações:

* Conversão da resposta JSON para DataFrame.
* Renomeação das colunas para nomes mais descritivos.
* Conversão das colunas numéricas para `float`.
* Conversão do timestamp para `int`.
* Conversão da coluna `create_date` para `datetime`.

---

# ✅ Boas Práticas Aplicadas

* Organização do pipeline em funções (`extract`, `transform` e `load`).
* Uso de constantes para configurações.
* Logging para acompanhamento da execução.
* Tratamento de exceções.
* Configuração através de variáveis de ambiente.
* Banco de dados executado em container Docker.
* Separação entre código e configurações.

---

# 🚀 Melhorias Futuras

* Implementar carga incremental.
* Adicionar testes automatizados.
* Agendar a execução do pipeline.
* Criar métricas de execução.
* Integrar com Apache Airflow.
* Disponibilizar o projeto em ambiente de nuvem.

---

# 👨‍💻 Autor

Projeto desenvolvido para fins de estudo e prática de conceitos de Engenharia de Dados, ETL, SQL, Docker e integração entre Python e PostgreSQL.
**