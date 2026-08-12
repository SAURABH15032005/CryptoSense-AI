# Pipeline Architecture — CryptoSense-AI

## End-to-End Pipeline
┌───────────────────────┐
│ Raw Dataset │
│ (dataset.csv) │
└──────────┬─────────────┘
│
▼
┌───────────────────────┐
│ Data Cleaning │
│ - Drop NaN │
│ - Parse dates │
│ - Sort chronologically │
└──────────┬─────────────┘
│
▼
┌───────────────────────┐
│ Feature Engineering │
│ - daily_return │
│ - price_range │
│ - volatility (target) │
│ - volume_marketcap_ratio │
│ - moving_average │
│ - rolling_volatility │
└──────────┬─────────────┘
│
▼
┌───────────────────────┐
│ Feature Scaling │
│ (StandardScaler) │
└──────────┬─────────────┘
│
▼
┌───────────────────────┐
│ Train/Test Split │
│ (80% / 20%) │
└──────────┬─────────────┘
│
▼
┌───────────────────────┐
│ Model Training │
│ RandomForestRegressor │
└──────────┬─────────────┘
│
▼
┌───────────────────────┐
│ Model Evaluation │
│ MAE, RMSE, R² Score │
└──────────┬─────────────┘
│
▼
┌───────────────────────┐
│ Save Artifacts │
│ crypto_model.pkl │
│ scaler.pkl │
└──────────┬─────────────┘
│
▼
┌───────────────────────┐
│ Flask Deployment │
│ (app.py) │
└──────────┬─────────────┘
│
▼
┌───────────────────────┐
│ User Prediction │
│ + Risk Level │
│ + PDF Report │
│ + Prediction History │
└───────────────────────┘
## Explanation

1. **Data Collection:** Historical daily records of 50+ cryptocurrencies (OHLC, volume, market cap)
2. **Preprocessing:** Cleaning and structuring raw data
3. **Feature Engineering:** Creating volatility-related and liquidity-related features
4. **Model Training:** Random Forest Regressor trained on engineered features
5. **Evaluation:** Performance measured using MAE, RMSE, R²
6. **Deployment:** Flask serves the trained model for real-time predictions
7. **User Interaction:** Users input OHLCV data and receive volatility prediction, risk level, and downloadable report