import pandas as pd

data = {
    "Name": ['Joe', None,'Mark','Anna','Tia','Ria','Stephe','Alpha'],
    "Age": [28, None, 32, 34, 40, 38, 42, 35],
    "Salary": [10000, None,14000,13000,12500,20000,17000,19000],
    "Performance Score" : [85,None,78,65,78,75,50,60]
}

df = pd.DataFrame(data)
#print(df)

#fill value in Nan
#df.fillna(0, inplace=True)

#filling calculated value
df["Age"].fillna(df["Age"].mean(), inplace=True)
print(df)
