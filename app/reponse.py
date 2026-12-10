from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

VERSION = "1.1.0"

def ok(resultat, status=200):
    return JSONResponse(
        {"resultat": resultat, "erreur": None, "version": VERSION},
        status_code=status,
    )

def fail(message, status):
    return JSONResponse(
        {"resultat": None, "erreur": message, "version": VERSION},
        status_code=status,
    )

def enregistrer_handlers(app):
    @app.exception_handler(HTTPException)
    async def http_exc(request, exc):
        return fail(str(exc.detail), exc.status_code)

    @app.exception_handler(RequestValidationError)
    async def validation_exc(request, exc):
        return fail("Paramètres invalides", 400)

    @app.exception_handler(Exception)
    async def generic_exc(request, exc):
        return fail("Erreur interne", 500)