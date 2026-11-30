from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib

model = joblib.load("cyberguard_model.joblib")
vectorizer = joblib.load("tfidf_vectorizer.joblib")

app = FastAPI(title="CyberGuard AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MessageRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "CyberGuard AI Backend is running!"}

@app.post("/predict")
def predict(data: MessageRequest):
    text = [data.message]
    transformed_text = vectorizer.transform(text)
    prediction = model.predict(transformed_text)[0]

    return {
        "message": data.message,
        "prediction": prediction
    }