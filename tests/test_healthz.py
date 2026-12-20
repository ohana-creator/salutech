from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_healthz_responde_ok() -> None:
    resposta = client.get("/healthz")
    assert resposta.status_code == 200
    assert resposta.json() == {"estado": "ok"}
