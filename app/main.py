from fastapi import FastAPI
from pydantic import BaseModel
from app.chatbot import get_answer

app = FastAPI()

class Question(BaseModel):
    query: str


@app.get("/")
def home():
    return {"message": "FAQ Chatbot API is running"}


@app.post("/ask")
def ask_question(question: Question):

    answer = get_answer(question.query)

    return {"answer": answer}