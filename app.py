from fastapi import FastAPI
from pydantic import BaseModel
from core import run
app=FastAPI(title='OpsPilot')
class Query(BaseModel):
    question: str
@app.post("/ask")
def ask(q:Query):
    return run(q.question)
