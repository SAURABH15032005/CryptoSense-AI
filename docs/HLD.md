# High-Level Design (HLD) — CryptoSense-AI

## 1. Introduction

CryptoSense-AI is a web-based Machine Learning application that predicts cryptocurrency market volatility using historical OHLC, volume, and market cap data.

## 2. System Overview

The system consists of four major layers:

1. **Data Layer** – Historical cryptocurrency dataset (CSV)
2. **Processing Layer** – Data cleaning, feature engineering, scaling
3. **Model Layer** – Random Forest Regressor for volatility prediction
4. **Presentation Layer** – Flask web application for user interaction

## 3. Architecture Diagram
User (Browser)
│
▼
Flask Web App (app.py)
│
├──► Feature Engineering (same as training)
│
├──► Scaler (scaler.pkl)
│
├──► ML Model (crypto_model.pkl)
│
├──► Prediction + Risk Classification
│
├──► PDF Report Generator
│
└──► Response to User (Result + History + Graphs)
## 4. Modules

| Module | Responsibility |
|--------|----------------|
| preprocessing.py | Data cleaning & feature engineering |
| train.py | Model training and evaluation |
| prediction.py | Prediction helper logic |
| charts.py | EDA graph generation |
| report_generator.py | PDF report creation |
| app.py | Flask routes and application logic |

## 5. Technology Stack

- **Backend:** Python, Flask
- **ML:** Scikit-learn (Random Forest Regressor)
- **Data Handling:** Pandas, NumPy
- **Visualization:** Matplotlib
- **Reporting:** ReportLab

## 6. Non-Functional Requirements

- Response time: prediction result within 1–2 seconds
- Scalability: model can be retrained with updated dataset
- Usability: simple web form for non-technical users

## 7. Deployment

Currently deployed locally using Flask's development server. Can be extended to production using Gunicorn + Nginx or cloud platforms (Heroku, Render, AWS).