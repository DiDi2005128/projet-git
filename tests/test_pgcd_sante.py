from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_pgcd_normal():
    r = client.get("/pgcd", params={"a": 12, "b": 18})
    assert r.status_code == 200
    assert r.json()["resultat"]["resultat"] == 6


def test_pgcd_limite_zero():
    r = client.get("/pgcd", params={"a": 0, "b": 5})
    assert r.status_code == 200
    assert r.json()["resultat"]["resultat"] == 5


def test_pgcd_erreur():
    r = client.get("/pgcd", params={"a": "abc", "b": 5})
    assert r.status_code in (400, 422)
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] is not None

def test_sante():
    r = client.get("/sante")
    assert r.status_code == 200
    assert r.json()["resultat"] == {"statut": "ok"}
