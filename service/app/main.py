from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware

from app.core.settings import settings
from sqlalchemy.orm import Session
from app.db.database import get_db
from sqlalchemy import text

# from .services import crud
from app.db.database import Base, engine
from app.routers import (
    auth,
    debt_payments,
    measures,
    meters,
    neighbors,
    payments,
    public_receipts,
)  # , meets, measures, collect_debts, debts

from . import models  # for create models

Base.metadata.create_all(bind=engine)

app = FastAPI()
# config for CORS
origins = [
    settings.CLIENT_URL_DEV,
    settings.CLIENT_URL_PROD,
    "http://192.168.100.6:5173", #for development internal network
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(neighbors.router)
app.include_router(measures.router)
app.include_router(meters.router)
app.include_router(debt_payments.router)
app.include_router(public_receipts.router)
app.include_router(payments.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/health")
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok"}
