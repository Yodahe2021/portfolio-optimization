import yfinance as yf
import pandas as pd
from pathlib import Path

# ----------------------------
# Configuration
# ----------------------------
START_DATE = "2015-01-01"
END_DATE = "2026-01-15"
ASSETS = {
    "TSLA": "Tesla Inc.",
    "BND": "Vanguard Total Bond Market ETF",
    "SPY": "S&P 500 ETF"
}

DATA_DIR = Path("data/processed")
DATA_DIR.mkdir(parents=True, exist_ok=True)

# ----------------------------
# Data Fetching Function
# ----------------------------
def fetch_asset_data(ticker: str, start: str, end: str) -> pd.DataFrame:
    """
    Fetch historical market data for a given asset.
    """
    df = yf.download(ticker, start=start, end=end, progress=False)
    df.reset_index(inplace=True)
    df["Asset"] = ticker
    return df


# ----------------------------
# Main Execution
# ----------------------------
def main():
    all_assets = []

    for ticker, name in ASSETS.items():
        print(f"Fetching data for {ticker} ({name})...")
        df = fetch_asset_data(ticker, START_DATE, END_DATE)
        all_assets.append(df)

        # Save individual asset data
        df.to_csv(DATA_DIR / f"{ticker}.csv", index=False)

    # Combine all assets into one DataFrame
    combined_df = pd.concat(all_assets, ignore_index=True)
    combined_df.to_csv(DATA_DIR / "all_assets.csv", index=False)

    print("✅ Data fetching completed successfully.")


if __name__ == "__main__":
    main()
