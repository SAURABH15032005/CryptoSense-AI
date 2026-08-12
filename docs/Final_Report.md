# Final Report — CryptoSense-AI
## Cryptocurrency Volatility Prediction

## 1. Objective

To build and deploy a Machine Learning model that predicts cryptocurrency market volatility using historical OHLC, volume, and market capitalization data, enabling better risk management for traders and investors.

## 2. Dataset Summary

- **Records:** 72,946 rows (before cleaning) → 70,453 rows (after feature engineering)
- **Cryptocurrencies:** 50+ (e.g., Bitcoin, Litecoin)
- **Columns:** open, high, low, close, volume, marketCap, timestamp, crypto_name, date

## 3. Data Preprocessing

- Removed missing values
- Converted date column to datetime and sorted chronologically
- Handled division-by-zero cases (volume/marketCap ratio)
- Removed infinite values generated during feature engineering

## 4. Feature Engineering

| Feature | Formula |
|---------|---------|
| daily_return | (close - open) / open |
| price_range | high - low |
| volatility (target) | (high - low) / close |
| volume_marketcap_ratio | volume / marketCap |
| moving_average | 7-day rolling mean of close |
| rolling_volatility | 7-day rolling std of daily_return |

## 5. Exploratory Data Analysis (EDA)

Three visualizations were generated:

1. **Price Trend** – Bitcoin closing price over time
2. **Volume Distribution** – Histogram showing trading volume spread
3. **Correlation Heatmap** – Relationship between numeric features

## 6. Model Selection

**Algorithm:** Random Forest Regressor

**Reason for selection:**
- Handles non-linear relationships well
- Robust to outliers common in financial data
- Provides good baseline performance without heavy tuning

## 7. Model Performance

| Metric | Value | Interpretation |
|--------|-------|----------------|
| MAE | 0.015413 | Average prediction error is very small |
| RMSE | 0.044957 | Low error magnitude, few large deviations |
| R² Score | 0.703760 | Model explains ~70% of variance in volatility |

## 8. Deployment

The trained model was deployed using a Flask web application with the following capabilities:

- Real-time volatility prediction from user-input OHLCV data
- Automatic risk classification (LOW / MEDIUM / HIGH)
- Prediction history tracking
- Downloadable PDF prediction reports
- EDA visualizations displayed on the dashboard

## 9. Key Insights

- Volatility is strongly influenced by the high-low price range relative to closing price
- Liquidity (volume/marketCap ratio) contributes meaningfully to volatility patterns
- Rolling/short-term volatility trends help capture near-term market instability

## 10. Conclusion

The CryptoSense-AI project successfully demonstrates an end-to-end Machine Learning pipeline — from raw data ingestion to a deployed, user-facing prediction system — for forecasting cryptocurrency volatility with a reasonably strong R² score of ~0.70.

## 11. Future Improvements

- Incorporate LSTM/time-series models for sequential pattern learning
- Add per-cryptocurrency historical lag features (not just single-row input)
- Deploy on cloud (Render/Heroku/AWS) for public access
- Add hyperparameter tuning (GridSearchCV / RandomizedSearchCV)