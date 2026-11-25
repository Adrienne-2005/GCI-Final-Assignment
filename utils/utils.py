import pandas as pd

def load_merged_data():
    client = pd.read_csv("data/Client.csv")
    record = pd.read_csv("data/Record.csv")
    df = pd.merge(client, record, on="Customer_ID", how="inner")
    return df