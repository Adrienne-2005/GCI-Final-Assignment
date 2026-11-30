# FOR PRE TESTING JOBLIB PURPOSES ONLY
# NOT INCLUDED FOR THE FINAL ASSIGNMENT OR THE CRITERIA NEEDED

import pandas as pd
from joblib import load

client = pd.read_csv("data/Client.csv")
record = pd.read_csv("data/Record.csv")

df = pd.merge(client, record, on = "Customer_ID", how = "inner", validate = "one_to_one" )
df["usage_trend_ratio"] = (df["mou_Mean"] / df["avg6mou"].replace(0, float("nan")))
df["overage_share"] = (df["ovrrev_Mean"] / df["rev_Mean"].replace(0, float("nan")))
df["drop_rate"] = (df["drop_blk_Mean"] / df["attempt_Mean"].replace(0, float("nan")))
X = df.drop(columns=["churn", "Customer_ID"])
model = load("result/data/churn_xgb_pipeline.joblib")
probabilities = model.predict_proba(X.head(5))[:, 1]

print("\nJOBLIB MODEL TEST")
print("Model:", type(model).__name__)
print("Predictions generated:", len(probabilities))

for i, probability in enumerate(probabilities):
    print(
        f"Customer {i + 1}: "
        f"{probability * 100:.2f}%"
    )

print("\nJoblib prediction test completed!")
