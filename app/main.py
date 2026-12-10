from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.conversion import celsius_fahrenheit, euros_devise, kg_livres, km_miles
from app.math import est_premier, factorielle, pgcd
from app.reponse import VERSION, enregistrer_handlers, fail, ok
from app.texte import compter_voyelles, est_palindrome, inverser

app = FastAPI()
enregistrer_handlers(app)




class LotRequest(BaseModel):
    operation: str
    valeurs: list[Any]


OPERATIONS_LOT = {
    "factorielle": (factorielle, int),
    "est_premier": (est_premier, int),
    "inverser": (inverser, str),
    "compter_voyelles": (compter_voyelles, str),
    "est_palindrome": (est_palindrome, str),
}

MESSAGES_TYPE = {
    int: "La valeur doit être un entier",
    str: "La valeur doit être une chaîne de caractères",
}


@app.get("/")
def accueil():
    return ok({"message": "API fonctionnelle"})


@app.post("/lot")
def appliquer_lot(requete: LotRequest):
    entree = OPERATIONS_LOT.get(requete.operation)
    if entree is None:
        return fail(f"Opération inconnue : {requete.operation}", 400)

    fonction, type_attendu = entree
    resultats = []
    for valeur in requete.valeurs:
        try:
            if type(valeur) is not type_attendu:
                raise ValueError(MESSAGES_TYPE[type_attendu])

            resultat = fonction(valeur)
        except ValueError as erreur:
            resultat = None
            message_erreur = str(erreur)
        else:
            message_erreur = None

        resultats.append(
            {
                "valeur": valeur,
                "resultat": resultat,
                "erreur": message_erreur,
            }
        )

    return ok(resultats)


@app.get("/texte/palindrome") 
def palindrome(texte: str = ""): 
    if texte == "": 
        raise HTTPException( 
            status_code=400, 
            detail="Le texte ne peut pas être vide" )
    return ok({
        "texte": texte,
        "est_palindrome": est_palindrome(texte)
    })

@app.get("/texte/voyelles") 
def voyelles(texte: str = ""): 
    if texte == "": 
        raise HTTPException( 
            status_code=400, detail="Le texte ne peut pas être vide" )
    return ok({
        "texte": texte,
        "nombre_voyelles": compter_voyelles(texte)
    })

@app.get("/texte/inverser") 
def inverser_texte(texte: str = ""): 
    if texte == "": 
        raise HTTPException( status_code=400, detail="Le texte ne peut pas être vide" )
    return ok({
        "texte_original": texte,
        "texte_inverse": inverser(texte)
    })
@app.get("/conversion/celsius-fahrenheit")
def convertir_celsius(celsius: float):
    try:
        resultat = celsius_fahrenheit(celsius)
        return ok({"celsius": celsius, "fahrenheit": resultat})
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/conversion/km-miles")
def convertir_km(km: float):
    try:
        resultat = km_miles(km)
        return ok({"km": km, "miles": resultat})
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/conversion/euros-devise")
def convertir_euros(montant: float, devise: str):
    try:
        resultat = euros_devise(montant, devise)
        return ok({"montant": montant, "devise": devise, "resultat": resultat})
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/conversion/kg-livres")
def convertir_kg_livres(kg: float):
    try:
        resultat = kg_livres(kg)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return ok({"kg": kg, "livres": resultat})
 
@app.get("/math/factorielle")
def factorielle_endpoint(n: int = 0):
    if n < 0:
        raise HTTPException(status_code=400, detail="Le nombre doit être positif")
    return ok({
        "nombre": n,
        "factorielle": factorielle(n)
    })

@app.get("/math/premier")
def premier(n: int = 0):
    if n < 0:
        raise HTTPException(status_code=400, detail="Le nombre doit être positif")
    return ok({
        "nombre": n,
        "est_premier": est_premier(n)
    })


@app.get("/pgcd")
def route_pgcd(a: int, b: int):
    try:
        return ok({"a": a, "b": b, "resultat": pgcd(a, b)})
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/sante")
def sante():
    return ok({"statut": "ok"})
