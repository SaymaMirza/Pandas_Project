#sorting data
#sorting data with single column
#df.sort_value(by="Column name", True/False, inplace = True)
import pandas as pd

data = {
    "Name": ['Joe','Tom','Mark','Anna','Tia','Ria','Stephe','Alpha'],
    "Age": [28, 30, 32, 34, 40, 38, 42, 35],
    "Salary": [10000, 12000,14000,13000,12500,20000,17000,19000],
    "Performance Score" : [85,90,78,65,78,75,50,60]
}

df = pd.DataFrame(data)
print(df)

#df.sort_values(by="Age", ascending=True, inplace=True)
#for sorting multiple columns
df.sort_values(by=["Age", "Salary"], ascending=[True, False], inplace=True )
print(df)