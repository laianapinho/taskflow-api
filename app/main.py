from fastapi import FastAPI

# Importa a Base (metadados) e o engine (conexão) para criar as tabelas
from app.database import Base, engine
# Importa o roteador de tarefas que definimos no arquivo de rotas
from app.routes import router as task_router

# Esta linha verifica todos os modelos que herdam de 'Base' (como a classe Task)
# e cria as tabelas fisicamente no banco de dados caso elas não existam.
Base.metadata.create_all(bind=engine)

# Instancia o aplicativo FastAPI
# As configurações de title, description e version aparecem na documentação /docs
app = FastAPI(
    title="TaskFlow API",
    description="API REST para gerenciamento de tarefas.",
    version="1.0.0"
)

# Define uma rota raiz (ponto de entrada)
# Útil para verificar se o servidor está online (Health Check)
@app.get("/")
def read_root():
    return {
        "message": "TaskFlow API is running"
    }

# Inclui as rotas do arquivo task_router no aplicativo principal.
# Agora todos os endpoints que definimos (/tasks) estão ativos.
app.include_router(task_router)
