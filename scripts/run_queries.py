import sqlite3
import pandas as pd

conn = sqlite3.connect("data/tataplay.db")

query = """
SELECT
    recharge_date,
    recharge_id,
    amount_inr,

    SUM(amount_inr) OVER (
        ORDER BY recharge_date,
                 recharge_id
    ) AS running_total

FROM recharges

WHERE subscriber_id = 'TP00010'
AND status = 'success';
"""

df = pd.read_sql(query, conn)

print(df)

print("\nNumber of Rows:")
print(len(df))

print("\nFinal Running Total:")
print(df["running_total"].iloc[-1])

conn.close()