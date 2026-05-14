#pd.concate([df1,df2], axis=0, ignore_index=True)
import pandas as pd
df_Region1= pd.DataFrame({
    "CustomerID":[1,2,3],
    "Name":["Annie", "Ellie", "Joe"]
})

df_Region2= pd.DataFrame ({
    "CustomerID":[4,5],
    "Name":["Roe", "Ash"]
})

df_concat = pd.concat([df_Region1,df_Region2], axis=0, ignore_index=True)
print(df_concat)
