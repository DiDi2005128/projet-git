from fastapi import FastAPI, HTTPException
from app.texte import est_palindrome, compter_voyelles, inverser
from app.reponse import ok, enregistrer_handlers

app = FastAPI()
enregistrer_handlers(app)

@app.get("/")
def accueil():
    return ok({"message": "API fonctionnelle"})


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