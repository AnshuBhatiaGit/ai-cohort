from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
import anthropic
import os

load_dotenv()

client = anthropic.Anthropic()
app = FastAPI()

# Route
@app.get("/")
def home():
    return {"message": "My first AI backend"}

# Pydantic class
class Question(BaseModel):
    question: str
    
@app.post("/ask")
def ask(data: Question):
    response = client.messages.create(
    model=os.getenv("ANTHROPIC_MODEL"),
    max_tokens=1024,
    messages=[{"role": "user","content": data.question}
    ]
)
    answer = ""
    for block in response.content:
        if block.type == "text":
            answer += block.text  
    
    return {"answer": answer}