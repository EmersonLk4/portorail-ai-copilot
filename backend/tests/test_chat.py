from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_chat_route_is_registered():
    # O endpoint ainda só devolve a mensagem recebida; a lógica de IA entra numa fase posterior.
    response = client.post("/api/chat", json={"message": "Olá"})

    assert response.status_code == 200
    assert response.json() == {"reply": "Mensagem recebida: Olá"}


def test_chat_rejects_missing_message():
    response = client.post("/api/chat", json={})

    assert response.status_code == 422
