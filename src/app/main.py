from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .db_ping import ping_mysql
from src.app.interfaces.api import router as api_router

app = FastAPI(title="Feonyks Backend")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://nav.feonyks.ru",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        # если ты открываешь фронт по IP в локалке:
        "http://192.168.4.25:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/db/ping")
def db_ping():
    return {"mysql": ping_mysql()}
