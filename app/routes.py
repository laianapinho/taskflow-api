from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

# Importa a conexão com o banco, o modelo de dados e os schemas de validação
from app.database import get_db
from app.models import Task
from app.schemas import TaskCreate, TaskResponse, TaskUpdate

# Cria o roteador para organizar as rotas sob o caminho "/tasks"
router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"] # Organiza a documentação automática (Swagger) sob este grupo
)

# --- ROTA PARA CRIAR TAREFA ---
@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate, db: Session = Depends(get_db)):
    """
    Recebe task_data (JSON), cria uma nova tarefa no banco e a retorna.
    Depends(get_db) injeta a sessão do banco de dados na função.
    """
    new_task = Task(
        title=task_data.title,
        description=task_data.description,
        status="pending"
    )

    db.add(new_task)       # Adiciona o objeto na fila do banco
    db.commit()            # Salva as alterações permanentemente
    db.refresh(new_task)   # Atualiza o objeto com dados do banco (como o ID gerado)

    return new_task


# --- ROTA PARA LISTAR TODAS AS TAREFAS ---
@router.get("/", response_model=List[TaskResponse])
def list_tasks(db: Session = Depends(get_db)):
    """Busca todas as tarefas registradas na tabela."""
    tasks = db.query(Task).all()
    return tasks


# --- ROTA PARA BUSCAR UMA TAREFA POR ID ---
@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    """Busca uma tarefa específica; se não existir, retorna erro 404."""
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return task


# --- ROTA PARA ATUALIZAR UMA TAREFA ---
@router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db)
):
    """Atualiza apenas os campos enviados no corpo da requisição."""
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verifica campo a campo o que o usuário quer mudar (se não for None, atualiza)
    if task_data.title is not None:
        task.title = task_data.title

    if task_data.description is not None:
        task.description = task_data.description

    if task_data.status is not None:
        task.status = task_data.status

    db.commit()            # Salva as modificações
    db.refresh(task)       # Recarrega os dados atualizados

    return task


# --- ROTA PARA DELETAR UMA TAREFA ---
@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Remove a tarefa do banco; retorna status 204 (Sem Conteúdo)."""
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    db.delete(task)        # Marca o objeto para exclusão
    db.commit()            # Confirma a exclusão no banco

    return None # Em status 204, não retornamos corpo na resposta