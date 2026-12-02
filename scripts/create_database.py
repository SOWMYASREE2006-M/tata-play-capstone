import pandas as pd
import sqlite3

subs = pd.read_csv("data/clean/subscribers.csv")
rech = pd.read_csv("data/clean/recharges.csv")
plans = pd.read_csv("data/raw/plans.csv")

conn = sqlite3.connect("data/tataplay.db")

subs.to_sql(
    "subscribers",
    conn,
    if_exists="replace",
    index=False
)

rech.to_sql(
    "recharges",
    conn,
    if_exists="replace",
    index=False
)

plans.to_sql(
    "plans",
    conn,
    if_exists="replace",
    index=False
)

print("Database created successfully!")

for table in ["subscribers", "recharges", "plans"]:
    count = pd.read_sql(
        f"SELECT COUNT(*) AS total FROM {table}",
        conn
    )
    print(f"\n{table}")
    print(count)

conn.close()