from fastapi import FastAPI
from sqlmodel import SQLModel

from database import engine
from routers.indikator import router as indikator_router
from routers.indikator_nilai import router as nilai_router

app = FastAPI(title="OTS API")

SQLModel.metadata.create_all(engine)

app.include_router(indikator_router)
app.include_router(nilai_router)
