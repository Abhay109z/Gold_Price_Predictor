# Gold Price Prediction Simulator (Indian Market)

A Full-Stack Machine Learning application that predicts/simulates the price of 24K Gold (per 10 Grams) in India based on global market indicators.

## 🚀 Project Overview
This project uses a **Random Forest Regressor** model trained on historical financial data. It takes four key global inputs to estimate the Indian gold rate:
* **S&P 500 Index:** Global equity market health.
* **US Crude Oil (USO):** Global inflation indicator.
* **Silver Price (SLV):** Precious metal correlation.
* **EUR/USD:** Currency strength benchmark.

## 🛠️ Tech Stack
* **Machine Learning:** Python, Scikit-Learn, Pandas.
* **Backend:** FastAPI (Python).
* **Frontend:** React.js (via CDN).
* **Conversion Logic:** Troy Ounce to Grams + USD to INR.

## 📂 Folder Structure
* `main.py`: Script to train and save the model.
* `api.py`: FastAPI backend that serves predictions and handles Indian market conversion.
* `index.html`: React-based UI for user interaction.
* `gold_model.sav`: The trained model file.

## 🏃 How to Run (Recommended)

### Quick Start
1. **Run the script:**
   ```bash
   ./run.sh
   ```
2. **Open Website:**
   Open **http://127.0.0.1:8000** in your browser.

### Manual Run
1. **Train Model (Optional):** `python main.py`
2. **Start API:** `uvicorn api:app --reload`
3. **Open Website:** Open **http://127.0.0.1:8000**

**Note:** The frontend is now served directly by the backend! Do not open `index.html` directly as a file.