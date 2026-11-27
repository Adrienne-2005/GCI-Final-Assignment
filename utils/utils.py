import pandas as pd

def load_merged_data():
    client_df = pd.read_csv("data/Client.csv")
    record_df = pd.read_csv("data/Record.csv")
    df = pd.merge(client_df, record_df, on="Customer_ID", how="inner")

    print(f"Client shape: {client_df.shape}")
    print(f"Record shape: {record_df.shape}")
    print(f"Merged data shape: {df.shape}")

    missing_summary = (
        df.isna()
        .sum()
        .sort_values(ascending=False)
        .to_frame("missing_count")
    )
    
    missing_summary["missing_percent"] = (
        missing_summary["missing_count"] / len(df) * 100
    )
    
    print("\nMissing Values Summary:")
    print(missing_summary)

    return df