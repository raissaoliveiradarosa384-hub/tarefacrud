from pydantic import BaseModel
from typing import Optional

#Entrada: criação de uma tarefa
class TarefaCriar(BaseModel):
    titulo: str
    descricao: Optional[str] = None

#Saída: Tarefa lida do banco
class TarefaResposta(BaseModel):
    id: int
    titulo: str
    descricao: Optional[str]
    concluida: bool
#Update: Classe de update
class TarefaUp(BaseModel):
    titulo: Optional[str]
    descricao: Optional[str]
    concluido: bool

class Config:
    from_attributes = True #lê do ORM