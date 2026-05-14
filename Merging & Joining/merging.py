#pd.merge(df1, df2, on="ColumnName", how = "type of join")

import pandas as pd
df_customers = pd.DataFrame({
    "CustomerID": [1,2,3,],
    "Name":["Kim","jim","Nim"]
})

df_orders= pd.DataFrame({
    "CustomerID":[1,2,4],
    "OrderAmount":[250,450,350]
})

df_merged= pd.merge(df_customers, df_orders, on="CustomerID", how = "right")
print(df_merged)