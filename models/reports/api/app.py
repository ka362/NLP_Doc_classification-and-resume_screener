from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()

vectorizer = joblib.load("models/tfidf_vectorizer.pkl")
model = joblib.load("models/document_classifier.pkl")


class DocumentInput(BaseModel):
    document_text: str


@app.get("/")
def home():
    return {
        "message": "NLP Document Classification API is running"
    }


@app.post("/predict")
def predict_document(data: DocumentInput):

    text_vectorized = vectorizer.transform(
        [data.document_text]
    )

    prediction = model.predict(text_vectorized)

    return {
        "document_text": data.document_text,
        "predicted_document_type": prediction[0]
    }