from fastapi import FastAPI
from .routes import key_routes
from .db import Base, engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI-Powered KMS", version="0.1")
app.include_router(key_routes.router, prefix="/keys")

@app.get("/")
def root():
    return {"message": "AI-Powered KMS is running 🚀"}
