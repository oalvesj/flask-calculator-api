# tests/test_calculator.py

import pytest
from services.calculator import calculate_average
from app import create_app

# ---------------- Testes da Lógica ( a função pura) ----------

def test_media_de_tres_numeros():
    assert calculate_average([2, 4, 6]) == 4

def test_media_com_um_numero():
    assert calculate_average([10]) == 10

def test_media_com_floats():
    assert calculate_average([1.5, 2.5]) == 2.0

def test_lista_vazia_lanca_erro():
    with pytest.raises(ValueError):
        calculate_average([])

def test_item_nao_numerico_lanca_erro():
    with pytest.raises(ValueError):
        calculate_average([1, 2, "banana"])

# ------ Testes da ROTA (integração) ------

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()

def test_rota_calcula_media(client):
    resposta = client.post("/calculator_4", json={"numbers": [10, 20, 30]})
    assert resposta.status_code == 200
    assert resposta.get_json()["average"] == 20

def test_rota_sem_chave_numbers_da_erro(client):
    resposta = client.post("/calculator_4", json={"valores": [1, 2]})
    assert resposta.status_code == 400

def test_rota_lista_vazia_da_erro(client):
    resposta = client.post("/calculator_4", json={"numbers": []})
    assert resposta.status_code == 400




    