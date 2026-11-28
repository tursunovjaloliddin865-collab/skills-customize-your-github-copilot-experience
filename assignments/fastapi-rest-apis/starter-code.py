from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()


class Book(BaseModel):
    id: int
    title: str
    author: str


books: list[Book] = []


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
