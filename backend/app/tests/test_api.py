import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    r = client.get('/')
    assert r.status_code == 200


def test_create_list_and_filter_by_cor():
    payload = {
        "veiculo": "Civic",
        "marca": "Honda",
        "ano": 2018,
        "cor": "Prata",
        "descricao": "Sedan",
        "vendido": False
    }
    post = client.post('/veiculos', json=payload)
    assert post.status_code == 201
    r = client.get('/veiculos?cor=prata')
    assert r.status_code == 200
