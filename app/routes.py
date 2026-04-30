from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

# Importações de dependências internas do projeto
from app.database import get_db
from app.models import Task
from app.schemas import TaskCreate, TaskResponse, TaskUpdate

# Instancia o roteador para agrupar as rotas sob o prefixo "/tasks"
router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

# --- CRIAR TAREFA ---
@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate, db: Session = Depends(get_db)):
    """Cria uma nova tarefa com status inicial 'pending'."""
    new_task = Task(
        title=task_data.title,
        description=task_data.description,
        status="pending"  # Define o estado inicial manualmente
    )
    db.add(new_task)       # Prepara o objeto para inserção
    db.commit()            # Persiste no banco de dados
    db.refresh(new_task)   # Recupera os dados gerados (como ID e datas)
    return new_task

# --- LISTAR TAREFAS ---
@router.get("/", response_model=List[TaskResponse])
def list_tasks(db: Session = Depends(get_db)):
    """Busca todas as tarefas registradas na tabela."""
    tasks = db.query(Task).all()  # Executa um SELECT * FROM tasks
    return tasks

# --- BUSCAR POR ID ---
@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    """Busca uma tarefa específica pelo ID."""
    task = db.query(Task).filter(Task.id == task_id).first() # Busca a primeira ocorrência

    if task is None:  # Se não encontrar nada, retorna erro 404
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return task

# --- ATUALIZAR TAREFA ---
@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_data: TaskUpdate, db: Session = Depends(get_db)):
    """Atualiza os dados de uma tarefa existente de forma parcial."""
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Atualiza apenas os campos que foram enviados (não nulos)
    if task_data.title is not None:
        task.title = task_data.title
    if task_data.description is not None:
        task.description = task_data.description
    if task_data.status is not None:
        task.status = task_data.status

    db.commit()      # Salva as alterações
    db.refresh(task) # Atualiza o objeto com o novo 'updated_at'
    return task

# --- DELETAR TAREFA ---
@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Remove uma tarefa existente pelo ID."""
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    db.delete(task) # Marca para remoção
    db.commit()     # Executa o DELETE no banco
    return None     # Retorno vazio conforme padrão HTTP 204

# --- PROCESSAR TAREFAS EM LOTE ---
@router.post("/process", response_model=List[TaskResponse])
def process_pending_tasks(db: Session = Depends(get_db)):
    """Simula o processamento assíncrono de tarefas pendentes."""

    # Busca todas as tarefas que possuem o status exatamente igual a "pending"
    pending_tasks = db.query(Task).filter(Task.status == "pending").all()

    # Se a lista estiver vazia, retorna uma lista vazia imediatamente
    if not pending_tasks:
        return []

    # Itera sobre cada tarefa encontrada e altera o status em memória
    for task in pending_tasks:
        task.status = "processed"

    # Envia o comando de COMMIT uma única vez para atualizar todas as tarefas
    db.commit()

    # Recarrega cada tarefa para garantir que os dados retornados reflitam o banco
    for task in pending_tasks:
        db.refresh(task)

    return pending_tasks