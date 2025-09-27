import threading
from datetime import datetime
from typing import List, Dict, Any

from .models import Veiculo, VeiculoInput

class VehicleRepository:
    marcas_validas = {
        "Ford", "Honda", "Volkswagen", "Chevrolet", "Toyota", "Fiat", "Hyundai", "Nissan", "Renault", "Peugeot", "BMW", "Mercedes-Benz", "Audi"
    }

    lista: List[Veiculo] = []
    _id_counter = 1
    _lock = threading.Lock()

    @classmethod
    def create(cls, input: VeiculoInput) -> Veiculo:
        if input.marca not in cls.marcas_validas:
            raise ValueError("Marca inválida")
        with cls._lock:
            id_ = cls._id_counter
            cls._id_counter += 1
        now = datetime.now().isoformat()
        v = Veiculo(
            id=id_,
            veiculo=input.veiculo,
            marca=input.marca,
            ano=input.ano,
            cor=input.cor,
            descricao=input.descricao,
            vendido=input.vendido,
            created=now,
            updated=now
        )
        cls.lista.append(v)
        return v

    @classmethod
    def update_full(cls, id: int, input: VeiculoInput) -> Veiculo:
        if input.marca not in cls.marcas_validas:
            raise ValueError("Marca inválida")
        idx = next((i for i, v in enumerate(cls.lista) if v.id == id), -1)
        if idx == -1:
            raise KeyError("Veículo não encontrado")
        current = cls.lista[idx]
        updated = current.copy(update={
            "veiculo": input.veiculo,
            "marca": input.marca,
            "ano": input.ano,
            "cor": input.cor,
            "descricao": input.descricao,
            "vendido": input.vendido,
            "updated": datetime.now().isoformat()
        })
        cls.lista[idx] = updated
        return updated

    @classmethod
    def update_partial(cls, id: int, map_: Dict[str, Any]) -> Veiculo:
        idx = next((i for i, v in enumerate(cls.lista) if v.id == id), -1)
        if idx == -1:
            raise KeyError("Veículo não encontrado")
        c = cls.lista[idx]

        nova_marca = map_.get("marca", c.marca)
        if nova_marca not in cls.marcas_validas:
            raise ValueError("Marca inválida")

        # parse ano
        ano = c.ano
        if "ano" in map_:
            a = map_["ano"]
            if isinstance(a, (int, float)):
                ano = int(a)
            elif isinstance(a, str):
                try:
                    ano = int(a)
                except:
                    ano = c.ano

        # parse vendido
        vendido = c.vendido
        if "vendido" in map_:
            v = map_["vendido"]
            if isinstance(v, bool):
                vendido = v
            elif isinstance(v, str):
                vl = v.strip().lower()
                if vl in ("true", "1", "yes", "sim"):
                    vendido = True
                elif vl in ("false", "0", "no", "nao", "não"):
                    vendido = False

        updated = c.copy(update={
            "veiculo": map_.get("veiculo", c.veiculo),
            "marca": nova_marca,
            "ano": ano,
            "cor": map_.get("cor", c.cor),
            "descricao": map_.get("descricao", c.descricao),
            "vendido": vendido,
            "updated": datetime.now().isoformat()
        })
        cls.lista[idx] = updated
        return updated

    @classmethod
    def delete(cls, id: int) -> bool:
        initial = len(cls.lista)
        cls.lista = [v for v in cls.lista if v.id != id]
        return len(cls.lista) < initial

