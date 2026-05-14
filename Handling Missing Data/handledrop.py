import pandas as pd

data = {
    "Name": ['Joe', None,'Mark','Anna','Tia','Ria','Stephe','Alpha'],
    "Age": [28, None, 32, 34, 40, 38, 42, 35],
    "Salary": [10000, None,14000,13000,12500,20000,17000,19000],
    "Performance Score" : [85,None,78,65,78,75,50,60]
}

df = pd.DataFrame(data)
#print(df)

#remove all the NAn values
df.dropna(inplace=True)

# drop rows with missing values
df.dropna(axis=0, inplace=True)

# drop Columns with missing values
df.dropna(axis=1, inplace=True)
