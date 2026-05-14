import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ['Joe','Tom','Mark','Anna','Tia','Ria','Stephe','Alpha'],
    "Age": [28, 30, 32, 34, 40, 38, 42, 35],
    "Salary": [10000, 12000,14000,13000,12500,20000,17000,19000],
    "Performance Score" : [85,90,78,65,78,75,50,60]
}

df = pd.DataFrame(data)
#print(df)

# adding column directly
df["Bonus"] = df["Salary"] * 0.1


#adding column to some location

df.insert(0, "Empoyee ID", [10,20,30,40,50,60,70,80])
print(df)

df.plot(x="Name", y=["Salary", "Bonus"], kind="barh")
plt.title("Salary and Bonus Comparison")
plt.show()

df.plot.pie(y="Performance Score", labels=df["Name"], autopct="%1.1f%%")