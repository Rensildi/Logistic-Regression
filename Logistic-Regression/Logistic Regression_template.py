import numpy as np
from numpy import *
from matplotlib import pyplot as plt


X = []  # Will hold the input features  (feature vectors)
y = []  # Will hold labels or target values


def loadDataSet():
    f=open('Question5.txt')
    # Read data line by line and use strip to remove the Spaces 
    for line in f.readlines():
        nline=line.strip().split() #Removes leading/trailing whitespace or newline characters, and splits the line into a list of strings separated by spaces
        '''
        example of strip and split => "3.5 2.1 1" -> after strip and split -> ['3.5', '2.1', '1']
        '''
        # X has two columns
        X.append([float(nline[0]),float(nline[1])]) # converts the first two values to floats --> added to x as a list [feature1, feature2]
        y.append(int(nline[2])) # converts the last value to int -> added to y
    return mat(X).T,mat(y) # convert list to a numpy matrix and transponse the matrix with .T
    # if x is n x 2 (n_samples, 2 features) --> .T --> 2 x n --> this needed for logistic regression
    # mat(y) converts labels to a column vector matrix

X,y=loadDataSet()


def sigmoid(x):
    #==========
    #todo '''complete the sigmoid function'''
    #==========
    '''
    So far i know that...
    sigmoid function: 1/1+e**(-x)
    x => Can be a number, list , matrix (array)
    Want the implementation to work if x is a numpy object which it is for Question5.txt a whole table and mat(X) and mat(y) will be rows and columns
    The exponent part => in python, 'e' can be represented as np.exp()
    
    numerator -> 1 / ()
    denominator -> 1 + np.exp(-x)
    '''
    return 1 / (1 + (np.exp(-x)))


def Logistic(X,y,W,b,n,alpha,iterations):
    
    '''
    X: input data -> (features, n_samples)
    y: labels
    W: weight -> vector with shape (features, 1)
    b: bias
    n: number of samples
    alpha: learning rate
    iterations: the number of iteration
    '''
    
    J = zeros((iterations,1))
    for i in range(iterations):   
        
        # step1 forward propagation
        #==========
        #todo '''complete forward propagation equation'''
        #==========
        ''' 
        Forward Propagation 
        
        1/1+e**-(W*X^i + b)
        I already have implemented the sigmoid just need the x value 
        
        we are transposing W matrix for the matrix multiplication because it requries inner dimensions to match
        
        @ --> is used for matrix multiplication (the dot product)
        it is only for 1D and 2D arrays but behaves differntly based on the dimension
        '''
        z = np.transpose(W) @ X + b
        y_hat = sigmoid(z)
        
        
        # compute cost function
        #==========
        #todo '''complete compute cost function equation'''
        #==========
        '''
        Cost function
        
        The formula for it:
        
        J = -1/n sum{n}{i=1}[y_ilog(y_hat_i) + (1-y_i)log(1-y_hat_i)]
        
        y* np.log(y_hat) -> multiplies true labels with predicted log probabliities
        (1-y) * log(1-y_hat) -> accounts for the samples with label 0
        sum -> will sum over all samples
        dividing by 'n' will get teh average cost
        will store the cost function in J[i]
        
        Tip: Dont index with i inside the sum function because vectorization handles all samples 
        np.sum automatically sums over all elements 
        
        Very important:
        
        cost_function = -(np.sum((y * (np.log(y_hat))) + ((1-y) * (np.log(1-y_hat))))) / n
        
        I have mixed np.atrix and np.ndarray
        
        np.matrix -> * means matrix multiplication not elementwise 
        
        to fix it:
        
        cost_function = -(np.sum(np.multiply(y, np.log(y_hat)) + np.multiply((1-y), np.log(1-y_hat)))) / n

        I am using np.multiply
        '''
        cost_function = -(np.sum(np.multiply(y, np.log(y_hat)) + np.multiply((1-y), np.log(1-y_hat)))) / n
        J[i] = cost_function
        
        # step2 backpropagation
        #==========
        #todo '''complete backpropagation equations'''
        #==========
        '''
        Backpropagation
        
        will calculate the gradients of the cost function with respect to the parameters W and b
        
        1. gradient of the weights dW
        
            Formula:
            
            dW = 1/n X dot_product (y_hat - y)**T
            
            y_hat - y => difference between predicted probabliities and true lables, shape (1, n_samples)
            
            X dot_product (y_hat - y)**T => Multiplies each feature by the error for all samples, to result in shape (features, 1), the same shape as W
            
            then multiply by 1/n => to take the average over all samples 
        
        2. gradient of the bias
            Formula: 
            db = 1/n sum(y_hat-y)
            db is a scalar -> the average error across all samples

        
        '''
        
        # TIP -> Vectorized multiplication autmoatically gives the gradient for all features no need for dW_1 and dW_2
        # gradient of the weights 
        dW = (1/n) * (X @ (np.transpose(y_hat - y)))
        
        # gradient of the bias
        db = (1/n) * (np.sum(y_hat - y))
        
        # step3 gradient descent
        #==========
        #todo '''complete gradientdescent equations'''
        #==========
        '''
        Gradient Decent
        
        For logistic regression:
        
        W = W - alpha * dW
        b = b - alpha * db
        
        alpha is the learning reate, controls step size
        dW and db are the gradients that were computed in backpropagation
        
        W and dW have the same shape which can subtract directly
        '''
        
        # Logistic regression for the weights
        W = W - alpha * dW
        
        # Logistic regression for the bias
        b = b - alpha * db
        
        
    return y_hat,W,b,J


def plotBestFit(X,y,J,W,b,n,y_hat):
    
    '''
    X: input data
    y: labels
    J: cost values
    W: weight
    b: bias
    n: number of samples
    y_hat: the predict labels from Logistic Regression 
    '''
    
    # Plot cost function figure
    #==========
    #todo '''complete the code to plot cost function results'''
    #==========
    '''
    Need to see how the cost decreases over iterations
    The inputs will be:
        J -> the cost array
        iterations -> len(J) basically
    '''
    x_axis = np.arange(0, len(J))
    y_axis = J
    plt.plot(x_axis, y_axis)
    plt.xlabel('Iteration')
    plt.ylabel('Cost')
    plt.title('Cost over iterations')
    plt.show()
    
    # Plot the final classification figure
    #==========
    #todo '''complete the code to Logistic Regression Classification Result'''
    #==========
    '''
    Need to show each data point in X
    Scatter plot for the data points 
    And then show the decision boundary
    
    For the decision boundary need to calculate:
    
    # Decision boundary: W_1 * x_1 + W_2 * x_2 + b - 0 --> x_2 = -(W_1 * x_1 + b)/W_2
    Credits: https://www.geeksforgeeks.org/python/matplotlib-pyplot-scatter-in-python/
    '''
    # Scatter plot data points
    for i in range(n):
        if y[0,i] == 1:
            plt.scatter(X[0,i], X[1,i], color='red', marker='o')
        else:
            plt.scatter(X[0,i], X[1,i], color='blue', marker='x')
    
    # Decision boundary: W_1 * x_1 + W_2 * x_2 + b - 0 --> x_2 = -(W_1 * x_1 + b)/W_2
    x1_values = np.linspace(np.min(X[0,:]), np.max(X[0,:]), 100)
    x2_values = -(W[0,0] * x1_values + b) / W[1,0]
    plt.plot(x1_values, x2_values, label="Decision Boundary")
    
    plt.xlabel("Feature I")
    plt.ylabel("Feature II")
    plt.title("Logisitc Regression (Classification)")
    plt.legend()
    plt.show()


num = X.shape[0]  # number of features
n = X.shape[1] # number of samples


# Initianlize the weights and bias
#==========
#todo '''complete the code to initianlize the weights and bias'''
#==========
'''
Setting up weights and bias:

It is a common practice to start with small random values, usually close to zero

np.random.randn(num,1)

bias is a scalar so it is safe to start with 0
'''
W = np.random.randn(num,1) * 0.01
b = 0


# Learning rate
#==========
#todo '''try different learning rates''
#==========
'''
Setting up the learning rate
Note: 
    - Will control how big the step is when updating the weights
    - If too large -> algorithm might overshoot thus not converge
    - If too small -> training will be very slow
    - will start with 0.01 for safe
'''
alpha=0.01



# Iterations
#==========
#todo '''try different Iterations''
#==========
'''
Setting up the iterations

Is the number of times to go through the entire dataset and update weights

Question for professor in the future lecture:
    - Is iterations the same as epochs?
'''
iterations = 1000


# Get the results from Logistic function
y_hat,W,b,J = Logistic(X, y, W, b, n, alpha, iterations)


# Plot figures
plotBestFit(X, y, J, W, b, n, y_hat)