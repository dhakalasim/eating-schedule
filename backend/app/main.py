from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import crud
from app.database import Base, SessionLocal, engine
from app.routes import router

app = FastAPI(title="Eating Schedule API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        crud.seed_if_empty(db)
    finally:
        db.close()
