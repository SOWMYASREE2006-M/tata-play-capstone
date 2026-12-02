import pandas as pd
import numpy as np

subs = pd.read_csv("data/raw/subscribers.csv")

print("Original Shape:", subs.shape)

# Remove duplicates
subs = subs.drop_duplicates()

print("After Removing Duplicates:", subs.shape)

# Standardize city names
city_mapping = {
    "Bombay": "Mumbai",
    "Madras": "Chennai",
    "Calcutta": "Kolkata",
    "Hyd": "Hyderabad",
    "Bangalore": "Bengaluru",
    "New Delhi": "Delhi"
}

subs["city"] = subs["city"].astype(str).str.strip()

subs["city"] = subs["city"].replace(city_mapping)

subs["city"] = subs["city"].str.lower()

subs["city"] = subs["city"].replace({
    "mumbai": "Mumbai",
    "delhi": "Delhi",
    "chennai": "Chennai",
    "bengaluru": "Bengaluru",
    "hyderabad": "Hyderabad",
    "pune": "Pune",
    "kolkata": "Kolkata"
})
# Standardize auto renew
subs["auto_renew"] = (
    subs["auto_renew"]
    .astype(str)
    .str.strip()
    .str.lower()
)

subs["auto_renew"] = subs["auto_renew"].replace({
    "yes": "Yes",
    "y": "Yes",
    "true": "Yes",
    "no": "No",
    "n": "No",
    "false": "No"
})

# Invalid ages -> NaN
subs.loc[
    (subs["age"] < 10) | (subs["age"] > 100),
    "age"
] = np.nan

print("\nCity Counts:")
print(subs["city"].value_counts())

print("\nAuto Renew Counts:")
print(subs["auto_renew"].value_counts())

# Save cleaned file
subs.to_csv(
    "data/clean/subscribers.csv",
    index=False
)

print("\nSaved Successfully!")