import numpy as np

def step_function(x):
    return np.where(x>=0,1,0)


x = np.array([[0,0],[0,1],[1,0],[1,1]])
y_and = np.array([[0],[0],[0],[1]])
y_or = np.array([[0],[1],[1],[1]])

class perceptron:
    def __init__(self,input_size,learning_rate=0.1,epochs=1000):
        self.weights = np.zeros((input_size,1))
        self.epochs = epochs
        self.learning_rate = learning_rate
        self.bias = 0
    
    def train(self,x,y):
        for _ in range(self.epochs):
            for inputs,labels in zip(x,y):
                inputs = inputs.reshape(-1,1)
                lin_output = np.dot(inputs.T,self.weights)+self.bias
                prediction = step_function(lin_output)
                err = labels - prediction
                self.weights+=self.learning_rate*err*inputs
                self.bias+=self.learning_rate*err

    def predict(self,x):
        lin_output = np.dot(x,self.weights)+self.bias
        return step_function(lin_output)

perceptron_and = perceptron(input_size=2)
perceptron_and.train(x,y_and)

perceptron_or = perceptron(input_size=2)
perceptron_or.train(x,y_or)

print('and prediction \n',perceptron_and.predict(x))
print('or prediction \n',perceptron_or.predict(x))


print('and prediction for input [1,0] \n',perceptron_and.predict(np.array([[1,0]])))
print('or prediction for input [1,0] \n',perceptron_or.predict(np.array([[1,0]])))


