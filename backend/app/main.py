from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from app.db.database import engine
from app.db.base import Base
from app.api.auth import router as auth_router

from app.api.users import router as users_router


from app.api.documents import router as document_router
from app.api.chat import router as chat_router

from app.services.vector_service import VectorService




app=FastAPI(title="InsightAI")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(document_router)
app.include_router(chat_router)
@app.on_event("startup")
def startup():
    #Base.metadata.create_all(bind=engine)
    VectorService.create_collection()

@app.get("/")
def root():
    return{
        "message":"Backend is running..."
    }
@app.get("/health")
def health():
    return{
        "status":"Healthy"
    }
@app.get("/db-check")
def dbCheck():
    try:
        with engine.connect as connection :
            connection.execute(text("Select 1"))
        return {
            "Database connection succesfull ..."
        }
    except Exception as e:
        return{
            "DataBase":str(e)
        }