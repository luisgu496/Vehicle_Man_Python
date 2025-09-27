from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta

from .models import VeiculoInput, Veiculo
from .repository import VehicleRepository

app = FastAPI(title="API de veículos (Python)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # dev only; restrict in production
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return "API de veículos funcionando!"

@app.get("/veiculos", response_model=List[Veiculo])
async def list_veiculos(marca: Optional[str] = None, ano: Optional[int] = None, cor: Optional[str] = None):
    base = list(VehicleRepository.lista)
    filtrado = [v for v in base if
                (marca is None or v.marca == marca) and
                (ano is None or v.ano == ano) and
                (cor is None or v.cor.lower() == cor.lower())]
    return filtrado

@app.get("/veiculos/{id}", response_model=Veiculo)
async def get_veiculo(id: int):
    v = next((v for v in VehicleRepository.lista if v.id == id), None)
    if v is None:
        raise HTTPException(status_code=404, detail="Veículo não encontrado")
    return v

@app.post("/veiculos", status_code=201, response_model=Veiculo)
async def create_veiculo(input: VeiculoInput):
    try:
        return VehicleRepository.create(input)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/veiculos/{id}", response_model=Veiculo)
async def update_full(id: int, input: VeiculoInput):
    try:
        return VehicleRepository.update_full(id, input)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.patch("/veiculos/{id}", response_model=Veiculo)
async def update_partial(id: int, request: Request):
    try:
        payload = await request.json()
    except Exception:
        payload = {}
    try:
        return VehicleRepository.update_partial(id, payload)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/veiculos/{id}")
async def delete_veiculo(id: int):
    removed = VehicleRepository.delete(id)
    if removed:
        return {"message": "Veículo removido com sucesso"}
    raise HTTPException(status_code=404, detail="Veículo não encontrado")

@app.get("/estatisticas/nao-vendidos")
async def nao_vendidos():
    count = sum(1 for v in VehicleRepository.lista if not v.vendido)
    return {"naoVendidos": count}

@app.get("/estatisticas/por-decada")
async def por_decada():
    por_decada = {}
    for v in VehicleRepository.lista:
        decada = (v.ano // 10) * 10
        key = f"Década {decada}"
        por_decada[key] = por_decada.get(key, 0) + 1
    return por_decada

@app.get("/estatisticas/por-marca")
async def por_marca():
    por_marca = {}
    for v in VehicleRepository.lista:
        por_marca[v.marca] = por_marca.get(v.marca, 0) + 1
    return por_marca

@app.get("/estatisticas/ultima-semana", response_model=List[Veiculo])
async def ultima_semana():
    uma_semana_atras = datetime.now() - timedelta(days=7)
    recentes = [v for v in VehicleRepository.lista if datetime.fromisoformat(v.created) > uma_semana_atras]
    return recentes

# To run locally for development: `uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload`

