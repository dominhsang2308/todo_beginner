from fastapi import FastAPI
from routers import todos

app = FastAPI(
    title = "Todo API - Beginner Level",
    description = "First project of FastAPI",
    version = "0.1.0"
)

app.include_router(todos.router, prefix="/api/todos", tags=["todos"])
@app.get("/")
def root():
    return {"message" : "This API IS WORKING FINE"}
