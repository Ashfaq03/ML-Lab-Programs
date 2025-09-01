from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

iris = load_iris()
x = iris.data


kmeans = KMeans(n_clusters=3,random_state=0)
labels = kmeans.fit_predict(x)
centroids = kmeans.cluster_centers_

plt.scatter(x[:,0],x[:,1],c=labels,cmap='viridis')
plt.scatter(centroids[:,0],centroids[:,1],marker='x',color='red',s=200)
plt.xlabel('sepal length')
plt.ylabel('sepal width')
plt.title('kmeans clustering of iris dataset')
plt.show()