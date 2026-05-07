from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

import joblib

# Load model
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# FastAPI app
app = FastAPI()

# Templates
templates = Jinja2Templates(directory="templates")


# Home page
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        name="index.html",
        request=request,
        context={}
    )


# Predict
@app.post("/predict", response_class=HTMLResponse)
async def predict(
    request: Request,
    text: str = Form(...)
):

    # Vectorize
    text_vector = vectorizer.transform([text])

    # Predict
    prediction = model.predict(text_vector)[0]

    return templates.TemplateResponse(
        name="index.html",
        request=request,
        context={
            "prediction": prediction,
            "text": text
        }
    )