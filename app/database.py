from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Caminho do banco SQLite.
# Esse arquivo será criado automaticamente na raiz do projeto.
DATABASE_URL = "sqlite:///./taskflow.db"

# Cria a conexão com o banco.
# O argumento check_same_thread é necessário para SQLite com FastAPI.
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Cria uma fábrica de sessões.
# Cada sessão representa uma conexão com o banco durante uma operação.
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Classe base usada para criar os modelos/tabelas.
Base = declarative_base()


# Função usada como dependência nas rotas.
# Ela abre uma sessão com o banco e fecha ao final da requisição.
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
