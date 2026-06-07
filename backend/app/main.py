from fastapi import FastAPI
from app.api.v1.routes import inventory

app = FastAPI()

app.include_router(inventory.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}