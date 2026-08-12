import os
import pandas as pd
import matplotlib.pyplot as plt


def generate_charts(csv_path):
    df = pd.read_csv(csv_path)

    os.makedirs("outputs/graphs", exist_ok=True)

    # -----------------------------
    # Close Price Trend
    # -----------------------------
    plt.figure(figsize=(12, 5))

    bitcoin = df[df["crypto_name"] == "Bitcoin"].head(500)

    plt.plot(bitcoin["close"])

    plt.title("Bitcoin Closing Price Trend")
    plt.xlabel("Days")
    plt.ylabel("Close Price")

    plt.tight_layout()

    plt.savefig("outputs/graphs/price_trend.png")

    plt.close()

    # -----------------------------
    # Volume Distribution
    # -----------------------------
    plt.figure(figsize=(8, 5))

    plt.hist(df["volume"], bins=50)

    plt.title("Volume Distribution")

    plt.tight_layout()

    plt.savefig("outputs/graphs/volume_distribution.png")

    plt.close()

    # -----------------------------
    # Correlation Heatmap
    # -----------------------------
    numeric = df.select_dtypes(include="number")

    corr = numeric.corr()

    plt.figure(figsize=(8, 6))

    plt.imshow(corr)

    plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
    plt.yticks(range(len(corr.columns)), corr.columns)

    plt.colorbar()

    plt.title("Correlation Heatmap")

    plt.tight_layout()

    plt.savefig("outputs/graphs/correlation_heatmap.png")

    plt.close()

    print("Graphs Saved Successfully!")