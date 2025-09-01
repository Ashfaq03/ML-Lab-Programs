import pandas as pd
from sklearn.metrics import confusion_matrix, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("Titanic-Dataset.csv")
df = df[['Survived','Pclass','Age','SibSp','Parch','Fare','Embarked']]

imputer = SimpleImputer(strategy="median")
df[['Age','Fare']] = imputer.fit_transform(df[['Age','Fare']])

df['Embarked'].fillna(df['Embarked'].mode()[0],inplace=True)
df['Embarked'] = LabelEncoder().fit_transform(df['Embarked'])

# Split the data
x=df.drop('Survived',axis=1)
y=df['Survived']
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)

classifier = GaussianNB()
classifier.fit(x_train,y_train)

y_pred = classifier.predict(x_test)

cm = confusion_matrix(y_test,y_pred)
print(cm)
acc = accuracy_score(y_test,y_pred)
print(acc)








