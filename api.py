from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, RedirectResponse
import pickle
import numpy as np
import pandas as pd
from pydantic import BaseModel
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load Model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, 'gold_model.sav')

try:
    model = pickle.load(open(model_path, 'rb'))
except FileNotFoundError:
    print(f"CRITICAL ERROR: Model file not found at {model_path}")
    model = None

class GoldInput(BaseModel):
    spx: float
    uso: float
    slv: float
    eur_usd: float

@app.get("/health")
def health_check():
    if model is None:
        return {"status": "error", "message": "Model not loaded"}
    return {"status": "ok"}

@app.post("/predict")
def predict(data: GoldInput):
    if model is None:
        return {"error": "Model not loaded. Please calculate model path."}
    
    # Use DataFrame to match training feature names
    input_df = pd.DataFrame([[data.spx, data.uso, data.slv, data.eur_usd]], 
                            columns=['SPX', 'USO', 'SLV', 'EUR/USD'])
    
    prediction_etf = model.predict(input_df)[0]
    
    price_per_gram_usd = (prediction_etf * 10) / 31.1035
    price_per_10g_usd = price_per_gram_usd * 10
    
    usd_to_inr = 83.5
    price_per_10g_inr = price_per_10g_usd * usd_to_inr
    
    return {
        "prediction_inr": round(float(price_per_10g_inr), 2),
        "prediction_usd_etf": round(float(prediction_etf), 2),
        "unit": "10 Grams (24K Gold)"
    }

# Mount static files last to ensure other routes take precedence
app.mount("/", StaticFiles(directory="static", html=True), name="static")