from flask import Flask, render_template, request, send_file, jsonify
import joblib
from datetime import datetime

from outputs.reports.report_generator import generate_report
from utils.live_data import get_live_bitcoin_price, get_bitcoin_history

app = Flask(__name__)

# Load Model & Scaler
model = joblib.load("models/crypto_model.pkl")
scaler = joblib.load("models/scaler.pkl")

# Prediction History
history = []


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    # User Inputs
    open_price = float(request.form["open"])
    high = float(request.form["high"])
    low = float(request.form["low"])
    close = float(request.form["close"])
    volume = float(request.form["volume"])
    marketcap = float(request.form["marketcap"])

    # ==========================
    # Feature Engineering
    # ==========================

    daily_return = (close - open_price) / open_price

    price_range = high - low

    volume_marketcap_ratio = volume / (marketcap + 1)

    moving_average = (open_price + high + low + close) / 4

    rolling_volatility = abs(daily_return)

    # Same 11 Features used during training
    features = [[
        open_price,
        high,
        low,
        close,
        volume,
        marketcap,
        daily_return,
        price_range,
        volume_marketcap_ratio,
        moving_average,
        rolling_volatility
    ]]

    # Scaling
    features = scaler.transform(features)

    # Prediction
    prediction = model.predict(features)[0]

    # Risk Level
    if prediction < 0.02:
        risk = "LOW"
    elif prediction < 0.05:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    # Save Prediction History
    history.append({
        "time": datetime.now().strftime("%H:%M:%S"),
        "prediction": round(float(prediction), 6),
        "risk": risk
    })

    # ==========================
    # Generate PDF Report
    # ==========================

    report_data = {
        "open": open_price,
        "high": high,
        "low": low,
        "close": close,
        "volume": volume,
        "marketcap": marketcap,
        "prediction": round(float(prediction), 6),
        "risk": risk
    }

    generate_report(report_data)

    return render_template(
        "index.html",
        prediction=round(float(prediction), 6),
        risk=risk,
        history=history[::-1],
        report_ready=True
    )


@app.route("/download-report")
def download_report():
    return send_file(
        "outputs/reports/prediction_report.pdf",
        as_attachment=True
    )


@app.route("/api/live-bitcoin")
def live_bitcoin():
    price_data = get_live_bitcoin_price()
    history_data = get_bitcoin_history(30)

    return jsonify({
        "price": price_data,
        "history": history_data
    })


if __name__ == "__main__":
    app.run(debug=True)