from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import cats, missions
from app.database import Base, engine, seed_db

def init_app() -> FastAPI:
    app = FastAPI(title="Spy Cat Agency API")

    @app.get("/")
    def read_root():
        return {"result": "Application has work!"}

    Base.metadata.create_all(bind=engine)
    seed_db()

    origins = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]

    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(cats.router, prefix="/api/v1/cats", tags=["Cats"])
    app.include_router(missions.router, prefix="/api/v1/missions", tags=["Missions"])

    return app

app = init_app()
