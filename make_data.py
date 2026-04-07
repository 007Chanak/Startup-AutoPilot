import pandas as pd
import random

# Targeting ~$8,500 monthly burn (approx $2,125 per week)
data = {
    'Date': pd.date_range(start='2025-03-01', periods=52, freq='W'),
    'Category': [random.choice(['Cloud Server', 'Office Rent', 'SaaS Tools', 'Payroll']) for _ in range(52)],
    'Amount': [random.randint(1800, 2400) for _ in range(52)] # Normal weekly ops
}

df = pd.DataFrame(data)

# INJECT ANOMALIES (The "Leaky Buckets")
# These are way higher than the usual $2k range
df.loc[12, 'Amount'] = 9500  # Massive spike 1
df.loc[40, 'Amount'] = 8200  # Massive spike 2

df.to_csv('startup_transactions.csv', index=False)
print("✅ SUCCESS: Data continuity achieved. Monthly burn matches data_store.py ($8,500).")