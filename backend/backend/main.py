
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import os

# Load Machine Learning model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = joblib.load(os.path.join(BASE_DIR, "cyberguard_model.joblib"))
vectorizer = joblib.load(os.path.join(BASE_DIR, "tfidf_vectorizer.joblib"))

# Create FastAPI application
app = FastAPI(title="CyberGuard AI")

# Allow communication with the website
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Message request format
class MessageRequest(BaseModel):
    message: str

# Home route
@app.get("/")
def home():
    return {
        "message": "CyberGuard AI Backend is running!"
    }

# Phishing detection
@app.post("/predict")
def predict(data: MessageRequest):

    text = [data.message]

    transformed_text = vectorizer.transform(text)

    prediction = model.predict(transformed_text)[0]

    return {
        "message": data.message,
        "prediction": prediction
    }

