import os
import joblib
import numpy as np

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)

from utils.preprocessing import load_and_preprocess_data


def train_model():

    # Load Dataset
    X, y, scaler = load_and_preprocess_data("dataset/dataset.csv")

    # Split Dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42
    )

    print("Training Started...")

    # Model
    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    print("Training Completed!")

    # Prediction
    y_pred = model.predict(X_test)

    # Evaluation
    mae = mean_absolute_error(y_test, y_pred)

    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)

    r2 = r2_score(y_test, y_pred)

    print("\n========== MODEL PERFORMANCE ==========")
    print(f"MAE  : {mae:.6f}")
    print(f"RMSE : {rmse:.6f}")
    print(f"R²   : {r2:.6f}")

    # Save Model
    os.makedirs("models", exist_ok=True)

    joblib.dump(model, "models/crypto_model.pkl")
    joblib.dump(scaler, "models/scaler.pkl")

    print("\nModel Saved Successfully!")
    print("Model  : models/crypto_model.pkl")
    print("Scaler : models/scaler.pkl")


if __name__ == "__main__":
    train_model()