import numpy as np
from scipy.cluster.hierarchy import linkage,dendrogram
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
iris = load_iris()
data = iris.data[:6]

def proximity_matrix(data):
    n = data.shape[0]
    matrix = np.zeros((n,n))
    for i in range(n):
        for j in range(i+1,n):
            matrix[i,j] = np.linalg.norm(data[i]-data[j])
            matrix[j,i] = matrix[i,j]
    return matrix

def plot_dendrogram(data,method):
    linkage_matrix = linkage(data,method=method)
    dendrogram(linkage_matrix)
    plt.title(f'Dendrogram- {method} linkage')
    plt.xlabel('data points')
    plt.ylabel('distance')
    plt.show()

print('proximity matrix:')    
print(proximity_matrix(data))
plot_dendrogram(data,'single')
plot_dendrogram(data,'complete')






