import pandas as pd
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())
# Customer ID has the most missing at 362 which is about 7.5%
# Unit Price is an object and should be a float
# Order Date has a type of object but should be datetime
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())