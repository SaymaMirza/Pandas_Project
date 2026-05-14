import pandas as pd
import matplotlib.pyplot as plt

labels = ['Apple', 'Banana', 'Mango', 'Orange']
sizes = [30, 25, 20, 25]

colors = ['gold', 'yellowgreen', 'lightcoral', 'lightskyblue']
explode = (0.1, 0, 0, 0)  # highlight first slice

plt.pie(sizes, labels=labels, colors=colors,
        autopct='%1.1f%%', startangle=90, explode=explode)

plt.axis('equal')  # makes circle perfect
plt.title('Fruit Distribution')
plt.show()






