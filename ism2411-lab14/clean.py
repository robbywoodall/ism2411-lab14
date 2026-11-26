import pandas as pd
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())
# Customer ID has the most missing at 362 which is about 7.5%
# Unit Price is an object and should be a float
# Order Date has a type of object but should be datetime
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())
print(df.shape)
df = df.dropna(subset=["order_id", "order_date"]) # no way to place these orders
# customer_id is missing in 7% of rows, but those sales still happened: keep them
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())
# Fill missing quantities with the mean because relatively
# few values are missing and we want to preserve the sales records.
print(df.shape)
print(df.isnull().sum())
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce") # Convert order dates to datetime and count unsuccessful conversions.
print(f"Bad dates: {df['order_date'].isnull().sum()}")
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False) # Remove currency symbols and commas before converting to float
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = df["unit_price"].astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int) # Convert quantities sold to integers.
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2) # Calculate revenue for each sales record.
print(df.dtypes) # Confirm updated data types.
