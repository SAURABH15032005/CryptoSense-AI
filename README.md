# CryptoSense-AI 🚀
### Cryptocurrency Volatility Prediction using Machine Learning

## 📌 Problem Statement

Cryptocurrency markets are highly volatile. This project builds a Machine Learning model to predict cryptocurrency volatility using historical OHLC (Open, High, Low, Close) prices, trading volume, and market capitalization. The goal is to help traders and financial institutions anticipate risk and make informed decisions.

## 📂 Project Structure

CryptoSense-AI/
├── app.py
├── train.py
├── requirements.txt
├── README.md
├── dataset/dataset.csv
├── models/crypto_model.pkl, scaler.pkl
├── outputs/reports/report_generator.py, prediction_report.pdf
├── static/css/style.css, static/images/*.png
├── templates/index.html
├── utils/preprocessing.py, prediction.py, charts.py
└── docs/HLD.md, LLD.md, Pipeline_Architecture.md, Final_Report.md

## ⚙️ Tech Stack

Python, Flask, Scikit-learn, Pandas, NumPy, Matplotlib, ReportLab, Random Forest Regressor

## 🔬 Features Engineered

- Daily Return = (close - open) / open
- Price Range = high - low
- Volatility (Target) = (high - low) / close
- Volume/MarketCap Ratio (liquidity)
- Moving Average (7-day rolling mean of close)
- Rolling Volatility (7-day rolling std of daily return)

## 📊 Model Performance

| Metric | Value |
|--------|-------|
| MAE  | 0.015413 |
| RMSE | 0.044957 |
| R² Score | 0.703760 |

## 🖥️ How to Run

cd CryptoSense-AI
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python train.py
python app.py

Open browser: http://127.0.0.1:5000

## 📥 Web App Features

- Real-time volatility prediction
- Risk Level classification (LOW / MEDIUM / HIGH)
- Prediction history table
- EDA visualizations
- Downloadable PDF prediction report

## 📄 Documentation

- docs/HLD.md
- docs/LLD.md
- docs/Pipeline_Architecture.md
- docs/Final_Report.md

## 👤 Author

Saurabh Kr Mishra