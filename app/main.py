from fastapi import FastAPI
from .database import Base, engine
from app.routes import files


Base.metadata.create_all(bind=engine)

app = FastAPI(title="File Parser CRUD API")

app.include_router(files.router)
