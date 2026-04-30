from datetime import datetime
from typing import Optional

from pydantic import BaseModel

# Schema para CRIAÇÃO: O que o usuário envia ao criar uma tarefa.
class TaskCreate(BaseModel):
    title: str                  # Obrigatório: Toda tarefa precisa de um título.
    description: Optional[str] = None  # Opcional: Pode ser nulo ou omitido.


# Schema para ATUALIZAÇÃO: O que o usuário pode mudar em uma tarefa existente.
class TaskUpdate(BaseModel):
    # Todos são opcionais porque o usuário pode querer atualizar apenas o status, 
    # ou apenas o título, sem precisar enviar o objeto inteiro.
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None


# Schema para RESPOSTA: O que a API devolve para o cliente (Frontend/Mobile).
class TaskResponse(BaseModel):
    id: int                     # O ID gerado pelo banco.
    title: str
    description: Optional[str]
    status: str
    created_at: datetime        # Datas formatadas automaticamente.
    updated_at: datetime

    # Configuração adicional do Pydantic
    class Config:
        # Permite que o Pydantic leia os dados mesmo que eles não sejam dicionários.
        # Essencial para converter modelos do SQLAlchemy (objetos) em JSON.
        # No Pydantic v1 era 'orm_mode = True'.
        from_attributes = True