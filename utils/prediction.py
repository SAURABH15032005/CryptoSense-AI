import joblib
import numpy as np

# Load Model
model = joblib.load("models/crypto_model.pkl")
scaler = joblib.load("models/scaler.pkl")


def predict_volatility(
    open_price,
    high_price,
    low_price,
    close_price,
    volume,
    market_cap,
):
    # Feature Engineering
    price_range = high_price - low_price
    liquidity = volume / (market_cap + 1)

    features = np.array([[
        open_price,
        high_price,
        low_price,
        close_price,
        volume,
        market_cap,
        price_range,
        liquidity
    ]])

    features = scaler.transform(features)

    prediction = model.predict(features)[0]

    return round(float(prediction), 6)