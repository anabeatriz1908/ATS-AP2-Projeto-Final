from fastapi.testclient import TestClient

from main import app
from database import get_db_connection
from services import buscar_produto, reduzir_estoque

client = TestClient(app)


def test_buscar_produto_existente():
    produto = buscar_produto("teclado")
    assert produto is not None
    assert produto["nome"] == "teclado"
    assert produto["preco"] == 200.0


def test_buscar_produto_inexistente():
    produto = buscar_produto("cadeira_gamer")
    assert produto is None


def test_reduzir_estoque():
    conn = get_db_connection()
    conn.execute("UPDATE produtos SET estoque = 5 WHERE nome = 'mouse'")
    conn.commit()
    conn.close()

    reduzir_estoque("mouse")

    produto = buscar_produto("mouse")
    assert produto["estoque"] == 4


def test_frontend_retorna_html():
    response = client.get("/")
    assert response.status_code == 200
    assert "GeekStore" in response.text
