from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.sql import func

# Base é a classe pai fornecida pelo SQLAlchemy que mantém o registro 
# de todos os modelos para que o banco saiba como criar as tabelas.
from app.database import Base

class Task(Base):
    """
    Representa a tabela 'tasks' no banco de dados.
    Cada instância desta classe será uma linha na tabela.
    """
    __tablename__ = "tasks"  # Define o nome da tabela no banco de dados

    # Chave primária: um ID único para cada tarefa. 
    # O index=True torna as buscas por ID mais rápidas.
    id = Column(Integer, primary_key=True, index=True)

    # Título da tarefa: Texto obrigatório (nullable=False).
    title = Column(String, nullable=False)

    # Descrição: Texto opcional (pode ser nulo).
    description = Column(String, nullable=True)

    # Status: Texto com valor padrão "pending". 
    # Garante que toda tarefa comece com um estado definido.
    status = Column(String, default="pending", nullable=False)

    # Data de criação:
    # server_default=func.now() diz ao BANCO DE DADOS para gerar o 
    # timestamp atual automaticamente no momento da inserção.
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Data de atualização:
    # Além do valor inicial, o onupdate=func.now() faz com que o SQLAlchemy
    # atualize este campo automaticamente sempre que a linha for modificada.
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )