import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA
x = load_iris().data
y = load_iris().target
pca = PCA(n_components=2)
x_projected = pca.fit_transform(x)
print('shape of data:',x.shape)
print('shape of transformed data:',x_projected.shape)

pc1 = x_projected[:,0]
pc2 = x_projected[:,1]
plt.scatter(pc1,pc2,c=y,cmap='jet')
plt.xlabel('pc1')
plt.ylabel('pc2')
plt.title('PCA')
plt.show()

