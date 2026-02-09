##Fast API is a class and knows how to:listen for HTTP requests,match URLs like /analyze,call your Python functions,return JSON
from fastapi import FastAPI
##Thhe Basemodel validates input , since Clients send JSON and JSON can be malformed.
from pydantic import BaseModel
##The thing uvicorn runs,the router, the traffic controller
app = FastAPI()

##Defining the shape of the JSON file I expect. if its not of the form {"text": "some string"}, reject it.
class TextIn(BaseModel):
    text: str

def summarize(text: str) -> str:
    return text[:50] + "..." if len(text) > 50 else text

def sentiment(text: str) -> str:
    if any(word in text.lower() for word in ["good", "great", "love"]):
        return "positive"
    if any(word in text.lower() for word in ["bad", "hate", "terrible"]):
        return "negative"
    return "neutral"

## When someone sends a GET request to /, run the function below
@app.get("/")
def home():
    return {"status": "running"}

@app.post("/analyze")
def analyze(data: TextIn):
    return {
        "summary": summarize(data.text),
        "sentiment": sentiment(data.text),
        "length": len(data.text),
        "words": len(data.text.split())
    }

'''
FastAPI:
converts dict → JSON
sets headers
sends HTTP response
'''

##Important CLI thing for running the prompt. I'm still learning
##python -m uvicorn main:app --reload

##http://127.0.0.1:8000/docs


