#df["ColumnName"].mean()
#df["ColumnName"].sum()
#df["ColumnName"].max()
#df["ColumnName"].min()
#df["ColumnName"].count()
#df["ColumnName"].std()


import pandas as pd
data ={
    "Name" : ["Bob", "Kim", "Joe"],
    "Age" : [30,27,38],
    "Salary": [30000,27000,40000]
}

df=pd.DataFrame(data)

AvgSalary = df["Salary"].mean()
print(AvgSalary)
