# a)Glass dataset
import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split

df = pd.read_csv("glass.csv")

y = df['Type'].values
x = df.drop('Type',axis=1).values

x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.3)

for metric in ['euclidean','manhattan']:
    clf = KNeighborsClassifier(n_neighbors=3,metric=metric)
    clf.fit(x_train,y_train)
    prediction=clf.predict(x_test)
    acc = accuracy_score(y_test,prediction)
    print(f"accuracy of model with {metric} distance: {acc}")





























# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.neighbors import KNeighborsClassifier
# from sklearn.metrics import accuracy_score

# # Load the dataset
# df = pd.read_csv('glass.csv')
# y = df['Type'].values
# X = df.drop('Type', axis=1).values

# # Split the data
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

# # List of distance metrics to use
# distance_metrics = ['euclidean', 'manhattan']

# # Loop over each metric, train model, predict and print accuracy
# for metric in distance_metrics:
#     clf = KNeighborsClassifier(n_neighbors=3, metric=metric)
#     clf.fit(X_train, y_train)
#     predictions = clf.predict(X_test)
#     accuracy = accuracy_score(y_test, predictions)
#     print(f"Accuracy with {metric} distance:", accuracy)





