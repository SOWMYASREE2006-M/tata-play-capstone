import pandas as pd

subs = pd.read_csv("data/raw/subscribers.csv")
rech = pd.read_csv("data/raw/recharges.csv")

print("=" * 50)
print("SUBSCRIBERS")
print("=" * 50)

print("Shape:")
print(subs.shape)

print("\nData Types:")
print(subs.dtypes)

print("\nMissing Values:")
print(subs.isnull().sum())

print("\nDuplicate Rows:")
print(subs.duplicated().sum())

print("\n" + "=" * 50)
print("RECHARGES")
print("=" * 50)

print("Shape:")
print(rech.shape)

print("\nData Types:")
print(rech.dtypes)

print("\nMissing Values:")
print(rech.isnull().sum())

print("\nDuplicate Rows:")
print(rech.duplicated().sum())