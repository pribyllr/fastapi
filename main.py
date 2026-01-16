#First FastAPI project
import logging
from fastapi import FastAPI
from routers import items, users

app = FastAPI()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("myap")

@app.get("/")
def read_root():
    logger.info("Root endpoint was called")
    return {"message": "Hello, FastAPI!"}

app.include_router(items.router, prefix="/items", tags=["items"])
app.include_router(users.router, prefix="/users", tags=["users"])