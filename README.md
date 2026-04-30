# TaskFlow API

API REST para gerenciamento de tarefas, desenvolvida em Python com FastAPI.

## Objetivo

O objetivo deste projeto é praticar conceitos de desenvolvimento backend, construção de APIs RESTful, persistência com banco de dados SQL, organização de código, versionamento com Git e execução da aplicação com Docker.

O sistema permite criar, listar, buscar, atualizar, remover e processar tarefas pendentes.

## Tecnologias utilizadas

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Uvicorn
- Docker
- Docker Compose
- Git e GitHub

## Funcionalidades

- Criar tarefas
- Listar todas as tarefas
- Buscar tarefa por ID
- Atualizar tarefa existente
- Remover tarefa
- Processar tarefas pendentes

## Fluxo de processamento

Ao criar uma nova tarefa, ela recebe automaticamente o status:

```text
pending
```

Ao executar a rota de processamento, todas as tarefas pendentes são atualizadas para:

```text
processed
```

Esse fluxo simula um processamento assíncrono simples, comum em sistemas que utilizam filas, workers ou mensageria.

## Estrutura do projeto

```text
taskflow-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── routes.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .gitignore
```

## Como executar localmente

### 1. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/taskflow-api.git
cd taskflow-api
```

### 2. Crie o ambiente virtual

```bash
python3 -m venv venv
```

### 3. Ative o ambiente virtual

No Linux:

```bash
source venv/bin/activate
```

No Windows:

```bash
venv\Scripts\activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Execute a aplicação

```bash
uvicorn app.main:app --reload
```

A API ficará disponível em:

```text
http://127.0.0.1:8000
```

A documentação interativa estará disponível em:

```text
http://127.0.0.1:8000/docs
```

## Como executar com Docker

### 1. Construir e executar o container

```bash
docker compose up --build
```

A API ficará disponível em:

```text
http://127.0.0.1:8000
```

A documentação interativa estará disponível em:

```text
http://127.0.0.1:8000/docs
```

### 2. Parar os containers

No terminal em execução:

```bash
CTRL + C
```

Depois execute:

```bash
docker compose down
```

## Rotas da API

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Verifica se a API está rodando |
| POST | `/tasks/` | Cria uma nova tarefa |
| GET | `/tasks/` | Lista todas as tarefas |
| GET | `/tasks/{task_id}` | Busca uma tarefa pelo ID |
| PUT | `/tasks/{task_id}` | Atualiza uma tarefa existente |
| DELETE | `/tasks/{task_id}` | Remove uma tarefa |
| POST | `/tasks/process` | Processa tarefas pendentes |

## Exemplos de uso

### Criar uma tarefa

**Requisição**

```http
POST /tasks/
```

**Corpo da requisição**

```json
{
  "title": "Estudar Docker",
  "description": "Criar Dockerfile para a API TaskFlow"
}
```

**Resposta esperada**

```json
{
  "id": 1,
  "title": "Estudar Docker",
  "description": "Criar Dockerfile para a API TaskFlow",
  "status": "pending",
  "created_at": "2026-04-30T10:00:00",
  "updated_at": "2026-04-30T10:00:00"
}
```

### Listar tarefas

**Requisição**

```http
GET /tasks/
```

**Resposta esperada**

```json
[
  {
    "id": 1,
    "title": "Estudar Docker",
    "description": "Criar Dockerfile para a API TaskFlow",
    "status": "pending",
    "created_at": "2026-04-30T10:00:00",
    "updated_at": "2026-04-30T10:00:00"
  }
]
```

### Buscar tarefa por ID

**Requisição**

```http
GET /tasks/1
```

**Resposta esperada**

```json
{
  "id": 1,
  "title": "Estudar Docker",
  "description": "Criar Dockerfile para a API TaskFlow",
  "status": "pending",
  "created_at": "2026-04-30T10:00:00",
  "updated_at": "2026-04-30T10:00:00"
}
```

### Atualizar uma tarefa

**Requisição**

```http
PUT /tasks/1
```

**Corpo da requisição**

```json
{
  "title": "Estudar FastAPI e Docker",
  "description": "Finalizar CRUD e execução com Docker",
  "status": "in_progress"
}
```

**Resposta esperada**

```json
{
  "id": 1,
  "title": "Estudar FastAPI e Docker",
  "description": "Finalizar CRUD e execução com Docker",
  "status": "in_progress",
  "created_at": "2026-04-30T10:00:00",
  "updated_at": "2026-04-30T10:30:00"
}
```

### Processar tarefas pendentes

**Requisição**

```http
POST /tasks/process
```

Antes do processamento, a tarefa possui o status:

```text
pending
```

Depois do processamento, a tarefa passa para:

```text
processed
```

**Resposta esperada**

```json
[
  {
    "id": 1,
    "title": "Estudar FastAPI e Docker",
    "description": "Finalizar CRUD e execução com Docker",
    "status": "processed",
    "created_at": "2026-04-30T10:00:00",
    "updated_at": "2026-04-30T10:35:00"
  }
]
```

### Remover uma tarefa

**Requisição**

```http
DELETE /tasks/1
```

**Resposta esperada**

```text
204 No Content
```

## Banco de dados

O projeto utiliza SQLite como banco de dados local.

O arquivo do banco é criado automaticamente ao executar a aplicação:

```text
taskflow.db
```

Esse arquivo não é enviado para o GitHub, pois está configurado no `.gitignore`.

## Docker

O projeto possui configuração com Docker e Docker Compose.

O `Dockerfile` define o ambiente da aplicação com Python, instala as dependências do projeto e executa a API com Uvicorn.

O `docker-compose.yml` facilita a execução da aplicação em container, expondo a porta `8000`.

## Uso de IA no desenvolvimento

Durante o desenvolvimento, ferramentas de IA foram utilizadas como apoio para organização do projeto, revisão de código, estruturação do README e sugestões de melhoria.

As sugestões foram avaliadas criticamente antes de serem incorporadas ao código.

## Aprendizados do projeto

Este projeto permitiu praticar:

- Criação de APIs RESTful
- Organização de rotas com FastAPI
- Validação de dados com Pydantic
- Persistência com SQLAlchemy e SQLite
- Operações CRUD
- Simulação de processamento assíncrono
- Configuração de ambiente com Docker
- Versionamento com Git e GitHub
- Escrita de documentação técnica

## Próximos passos

- Adicionar testes automatizados com Pytest
- Substituir SQLite por PostgreSQL
- Implementar fila real com Redis e worker
- Adicionar autenticação simples
- Melhorar validações de status
- Criar ambiente de desenvolvimento e produção separados

## Status do projeto

Projeto funcional com CRUD, persistência em banco de dados, rota de processamento de tarefas e execução via Docker.
