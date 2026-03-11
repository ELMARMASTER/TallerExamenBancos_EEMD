from fastapi import FastAPI

from app.infrastructure.api.user_router import router

app = FastAPI(title="Examen taller de desarollo Banco Nombre Saldo Tipo ")

app.include_router(router)
