from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from schemas import TarefaCriar, TarefaResposta, TarefaUp
from models import Tarefa
from sqlalchemy.orm import Session

router = APIRouter()

@router.get("/tarefas", response_model=list[TarefaResposta])
def get_tarefas(db: Session = Depends(get_db)):
    return db.query(Tarefa).all()

@router.post("/tarefas", response_model=TarefaResposta)
def create_tarefa(tarefa: TarefaCriar, db: Session = Depends(get_db)):
    tf = Tarefa(tarefa.model_dump())
    db.add(tf)
    db.commit()
    db.refresh(tf)
    return tf

@router.get("/tarefas/{tarefa_id}", response_model=TarefaResposta)
def get_tarefa(tarefa_id: int, db: Session = Depends(get_db)):
    tarefa = db.query(Tarefa).filter(Tarefa.id == tarefa_id).first()

    if not tarefa:
        raise HTTPException(404, "Tarefa não existe")

    return tarefa

@router.delete("tarefas/{tarefa_id}")
def get_tarefa(tarefa_id: int, db: Session = Depends(get_db)):
    tarefa = db.query(Tarefa).filter(Tarefa.id == tarefa_id).first()
    
    if not tarefa:
        raise HTTPException(404, "Tarefa não encontrada")
    
    tarefa.delete()
    db.commit()

    return {"message": "Tarefa deletada com sucesso"}

@router.post("tarefa/{tarefa_id}", response_model=TarefaResposta)
def update_tarefa(tarefa_id: int, up: TarefaUp,db: Session = Depends(get_db)):
    tb = db.query(Tarefa).filter(Tarefa.id == tarefa_id).first()
    if not tb:
        raise HTTPException(404, "Tarefa não encontrada")
    
    tb.titulo = up.titulo
    tb.descricao = up.descricao
    tb.concluida = up.concluido

    db.commit()
    db.refresh(tb)

    return tb
