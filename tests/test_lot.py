import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.mark.parametrize(
    ("operation", "valeurs", "resultats"),
    [
        ("factorielle", [3, 5], [6, 120]),
        ("est_premier", [7, 8], [True, False]),
        ("inverser", ["bonjour", "salut"], ["ruojnob", "tulas"]),
        ("compter_voyelles", ["Bonjour", "salut"], [3, 2]),
        ("est_palindrome", ["radar", "chat"], [True, False]),
    ],
)
def test_lot_valide(operation, valeurs, resultats):
    response = client.post(
        "/lot",
        json={"operation": operation, "valeurs": valeurs},
    )

    assert response.status_code == 200
    assert response.json() == {
        "resultat": [
            {"valeur": valeur, "resultat": resultat, "erreur": None}
            for valeur, resultat in zip(valeurs, resultats)
        ],
        "erreur": None,
        "version": "1.1.0",
    }


def test_lot_continue_apres_une_valeur_invalide():
    response = client.post(
        "/lot",
        json={"operation": "factorielle", "valeurs": [3, -1, 5]},
    )

    assert response.status_code == 200
    assert response.json() == {
        "resultat": [
            {"valeur": 3, "resultat": 6, "erreur": None},
            {
                "valeur": -1,
                "resultat": None,
                "erreur": "Le nombre doit être positif",
            },
            {"valeur": 5, "resultat": 120, "erreur": None},
        ],
        "erreur": None,
        "version": "1.1.0",
    }


def test_lot_type_invalide_ne_bloque_pas_les_autres():
    response = client.post(
        "/lot",
        json={"operation": "factorielle", "valeurs": [3, 2.5, "a", 5]},
    )

    assert response.status_code == 200
    resultats = response.json()["resultat"]
    assert resultats[0]["resultat"] == 6
    assert resultats[1]["erreur"] == "La valeur doit être un entier"
    assert resultats[2]["erreur"] == "La valeur doit être un entier"
    assert resultats[3]["resultat"] == 120


def test_lot_operation_inconnue():
    response = client.post(
        "/lot",
        json={"operation": "inconnue", "valeurs": [3]},
    )

    assert response.status_code == 400
    assert response.json() == {
        "resultat": None,
        "erreur": "Opération inconnue : inconnue",
        "version": "1.1.0",
    }
