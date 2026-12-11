from fastapi import FastAPI,APIRouter
from app.routes.auth import router as auth_router
from app.models.user_model import Base
from app.middleware.config import engine
from app.routes.ai import router as ai
from app.routes.auth import router as auth
from app.routes.documents import router as documents





app =FastAPI(title="Ai Developer Assistant")

app.include_router(auth_router)

Base.metadata.create_all(bind=engine)

@app.get('/')
def home():
    return {'Massage ':'AI Developer Assistant API is running'}



app.include_router(ai)
app.include_router(auth)
app.include_router(documents)