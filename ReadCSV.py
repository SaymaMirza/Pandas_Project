import pandas as pd
df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
#print(df)


#by default diaplays first and last 5 rows when not provided vaalue
#print(df.head(10))
#print(df.tail(10))

# Shapes and columns
#print(df.shape)
#print(df.columns)

# to get particular column

Sales = df["SALES"]
print(Sales.head())