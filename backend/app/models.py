from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Veiculo(BaseModel):
    id: int
    veiculo: str
    marca: str
    ano: int
    cor: str
    descricao: str
    vendido: bool
    created: str
    updated: str

class VeiculoInput(BaseModel):
    veiculo: str
    marca: str
    ano: int
    cor: str
    descricao: str
    vendido: bool
