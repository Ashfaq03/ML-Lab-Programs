import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("ToyotaCorolla.csv")

plt.boxplot(data[['Price','HP','KM']])
plt.xticks([1,2,3],['Price','HP','KM'])
plt.show()


