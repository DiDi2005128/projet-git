from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_accueil_format():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["erreur"] is None
    assert r.json()["version"] == "1.1.0"

def test_palindrome_route():
    r = client.get("/texte/palindrome?texte=radar")
    assert r.status_code == 200
    assert r.json()["resultat"]["est_palindrome"] is True
    assert r.json()["erreur"] is None

def test_palindrome_route_vide():
    r = client.get("/texte/palindrome?texte=")
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] == "Le texte ne peut pas être vide"
    assert r.json()["version"] == "1.1.0"

def test_route_inconnue():
    r = client.get("/nimporte-quoi")
    assert r.status_code == 404
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] is not None

def test_voyelles_route():
    r = client.get("/texte/voyelles?texte=Bonjour")
    assert r.status_code == 200
    assert r.json()["resultat"]["nombre_voyelles"] == 3

def test_inverser_route_vide():
    r = client.get("/texte/inverser?texte=")
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] == "Le texte ne peut pas être vide"