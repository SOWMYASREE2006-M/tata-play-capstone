import pandas as pd

df = pd.read_csv("data/clean/model_data.csv")

print("Shape:", df.shape)

print("\nTarget Distribution:")
print(df["churned"].value_counts())

print("\nLeakage Columns Analysis")

print("\nclosure_request_logged vs churned")
print(
    pd.crosstab(
        df["closure_request_logged"],
        df["churned"]
    )
)

print("\nnext_cycle_recharge_inr stats")
print(
    df.groupby("churned")[
        "next_cycle_recharge_inr"
    ].describe()
)