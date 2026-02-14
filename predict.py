import pickle
import numpy as np

model = pickle.load(open('gold_model.sav', 'rb'))

print("--- Gold Price Manual Predictor ---")

try:
    spx = float(input("Enter S&P 500 Index (SPX): "))
    uso = float(input("Enter Oil Price (USO): "))
    slv = float(input("Enter Silver Price (SLV): "))
    eur_usd = float(input("Enter EUR/USD Rate: "))

    input_data = np.array([[spx, uso, slv, eur_usd]])

    prediction = model.predict(input_data)

    print(f"\nPredicted Gold Price: ${prediction[0]:.2f}")

except Exception as e:
    print(f"Error: Please enter valid numbers. {e}")