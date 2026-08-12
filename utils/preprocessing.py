import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler


def load_and_preprocess_data(path):

    # Load dataset
    df = pd.read_csv(path)

    print("Original Data Shape:", df.shape)


    # Remove missing values
    df = df.dropna()


    # Convert date column
    df['date'] = pd.to_datetime(df['date'])


    # Sort data by date
    df = df.sort_values(by='date')


    # =========================
    # Feature Engineering
    # =========================


    # Daily Return
    df['daily_return'] = (
        (df['close'] - df['open']) / df['open']
    )


    # Price Range
    df['price_range'] = (
        df['high'] - df['low']
    )


    # Volatility (Target Feature)
    df['volatility'] = (
        (df['high'] - df['low']) / df['close']
    )


    # Volume / Market Cap Ratio
    # Avoid division by zero
    df['volume_marketcap_ratio'] = (
        df['volume'] /
        df['marketCap'].replace(0, np.nan)
    )


    # 7 Days Moving Average
    df['moving_average'] = (
        df['close']
        .rolling(window=7)
        .mean()
    )


    # Rolling Volatility
    df['rolling_volatility'] = (
        df['daily_return']
        .rolling(window=7)
        .std()
    )


    # Remove infinity values
    df = df.replace(
        [np.inf, -np.inf],
        np.nan
    )


    # Remove remaining NaN values
    df = df.dropna()


    # =========================
    # Model Features
    # =========================

    features = [
        'open',
        'high',
        'low',
        'close',
        'volume',
        'marketCap',
        'daily_return',
        'price_range',
        'volume_marketcap_ratio',
        'moving_average',
        'rolling_volatility'
    ]


    X = df[features]


    # Target Variable
    y = df['volatility']


    # Scaling
    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)


    print("Processed Data Shape:", X_scaled.shape)


    return X_scaled, y, scaler