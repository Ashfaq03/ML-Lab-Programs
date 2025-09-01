import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("ToyotaCorolla.csv")
x = data['KM']
y = data['Doors']
z=data['Price']
plt.scatter(x,y,c=z,cmap="jet")
plt.title("Scatter Plot")
plt.xlabel("KM")
plt.ylabel("Doors")
plt.show()
