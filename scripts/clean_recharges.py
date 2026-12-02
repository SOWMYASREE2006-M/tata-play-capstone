import pandas as pd

# Load raw files
rech = pd.read_csv("data/raw/recharges.csv")
subs = pd.read_csv("data/clean/subscribers.csv")

print("Original Shape:", rech.shape)

# Remove duplicate rows
rech = rech.drop_duplicates()

print("After Duplicate Removal:", rech.shape)

# Keep only valid subscribers
rech = rech[
    rech["subscriber_id"].isin(subs["subscriber_id"])
]

print("After Removing Invalid Subscribers:", rech.shape)

# Status cleanup
rech["status"] = (
    rech["status"]
    .astype(str)
    .str.strip()
    .str.lower()
)

print("\nStatus Counts:")
print(rech["status"].value_counts())

# Parse dates
rech["recharge_date"] = pd.to_datetime(
    rech["recharge_date"],
    errors="coerce"
)

print("\nInvalid Dates:")
print(rech["recharge_date"].isna().sum())
# Convert amount_inr to numeric

rech["amount_inr"] = (
    rech["amount_inr"]
    .astype(str)
    .str.replace("INR ", "", regex=False)
)

rech["amount_inr"] = pd.to_numeric(
    rech["amount_inr"],
    errors="coerce"
)

print("\nMissing Amounts:")
print(rech["amount_inr"].isna().sum())

print("\nAmount Data Type:")
print(rech["amount_inr"].dtype)

print("\nTotal Successful Recharge Amount:")
print(
    rech.loc[
        rech["status"] == "success",
        "amount_inr"
    ].sum()
)
# Save temporarily
rech.to_csv(
    "data/clean/recharges.csv",
    index=False
)

print("\nSaved Successfully!")