import pandas as pd

df = pd.read_csv(
    "data/clean/segments.csv"
)

# Only keep customers with a predicted future recharge
risk_df = df.copy()

risk_df["revenue_at_risk"] = (
    risk_df["monthly_recharge_inr"]
    * risk_df["churned"]
)

risk_df = risk_df.sort_values(
    by="revenue_at_risk",
    ascending=False
)

print(
    risk_df[
        [
            "subscriber_id",
            "monthly_recharge_inr",
            "churned",
            "revenue_at_risk"
        ]
    ].head(20)
)

risk_df.to_csv(
    "retention_priority.csv",
    index=False
)

print("\nSaved retention_priority.csv")