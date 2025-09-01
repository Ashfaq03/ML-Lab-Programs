import matplotlib.pyplot as plt
from sklearn.datasets import load_iris 
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA

x=load_iris().data
y=load_iris().target
lda = LDA(n_components=2)
x_projected = lda.fit_transform(x,y)
print('shape of data',x.shape)
print('shape of transformed data',x_projected.shape)
ld1 = x_projected[:,0]
ld2 = x_projected[:,1]
plt.scatter(ld1,ld2,c=y,cmap='jet')
plt.xlabel('ld1')
plt.ylabel('ld2')
plt.title('LDA')
plt.show()
