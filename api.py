from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pickle
import numpy as np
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
model = pickle.load(open(model_path, 'rb'))

class GoldInput(BaseModel):
    spx: float
    uso: float
    slv: float
    eur_usd: float

@app.post("/predict")
def predict(data: GoldInput):
    
    prediction_etf = model.predict(np.array([[data.spx, data.uso, data.slv, data.eur_usd]]))[0]
    
    price_per_gram_usd = (prediction_etf * 10) / 31.1035
    price_per_10g_usd = price_per_gram_usd * 10
    
    usd_to_inr = 83.5
    price_per_10g_inr = price_per_10g_usd * usd_to_inr
    
    return {
        "prediction_inr": round(float(price_per_10g_inr), 2),
        "prediction_usd_etf": round(float(prediction_etf), 2),
        "unit": "10 Grams (24K Gold)"
    }