# Low-Level Design (LLD) — CryptoSense-AI

## 1. Module: preprocessing.py

**Function:** `load_and_preprocess_data(path)`

- **Input:** CSV file path
- **Steps:**
  1. Load dataset using pandas
  2. Drop missing values
  3. Convert `date` column to datetime and sort
  4. Feature Engineering:
     - `daily_return = (close - open) / open`
     - `price_range = high - low`
     - `volatility = (high - low) / close` (target)
     - `volume_marketcap_ratio = volume / marketCap`
     - `moving_average = close.rolling(7).mean()`
     - `rolling_volatility = daily_return.rolling(7).std()`
  5. Remove infinite/NaN values
  6. Scale features using StandardScaler
- **Output:** `X_scaled, y, scaler`

## 2. Module: train.py

**Function:** `train_model()`

- Loads preprocessed data
- Splits into train (80%) / test (20%)
- Trains `RandomForestRegressor(n_estimators=100)`
- Evaluates using MAE, RMSE, R²
- Saves model → `models/crypto_model.pkl`
- Saves scaler → `models/scaler.pkl`

## 3. Module: app.py

### Route: `/` (GET)
Renders `index.html` (input form)

### Route: `/predict` (POST)
- Receives form inputs: open, high, low, close, volume, marketcap
- Recomputes the same 11 features used during training
- Scales features using saved scaler
- Predicts volatility using saved model
- Classifies risk:
  - `< 0.02` → LOW
  - `0.02 – 0.05` → MEDIUM
  - `> 0.05` → HIGH
- Appends result to in-memory `history` list
- Generates PDF report via `generate_report()`
- Renders `index.html` with prediction, risk, history

### Route: `/download-report` (GET)
- Sends generated PDF file as attachment

## 4. Module: report_generator.py

**Function:** `generate_report(data)`

- Creates `outputs/reports/prediction_report.pdf`
- Builds a table with input features, prediction, and risk level
- Uses ReportLab's `SimpleDocTemplate` and `Table`

## 5. Module: charts.py

**Function:** `generate_charts(csv_path)`

- Generates and saves:
  - `price_trend.png` (Bitcoin closing price trend)
  - `volume_distribution.png` (histogram of volume)
  - `correlation_heatmap.png` (feature correlation matrix)

## 6. Data Flow Between Modules

```
dataset.csv → preprocessing.py → train.py → crypto_model.pkl + scaler.pkl
                                                    │
User Input (Flask Form) → app.py ──────────────────┘
        │
        ├──► prediction + risk
        ├──► report_generator.py → PDF
        └──► index.html (rendered output)
```