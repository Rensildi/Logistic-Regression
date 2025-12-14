
# Practice using numpy 

#  

# ###  Array operations in numpy

# #### 1. Import numpy package
import numpy as np


# #### 2. Create a one-dimensional array a and initialize as [4,5,6]. 
a = np.array([4,5,6])
# #### (1) Print the type of a
print('Type of a: ', type(a))
# #### (2) Print the shape of a
print('Shape of a: ', a.shape)
# #### (3) Print the first element in a (the value should be 4)
print('First element of a', a[0])



# #### 3. Create a two-dimensional array b and initialize as [ [4,5,6], [1,2,3] ]. 
b = np.array([[4,5,6], [1,2,3]])
# #### (1) Print the shape of b
print('Shape of b: ', b.shape)
# #### (2) Print b(0,0), b(0,1), b(1,1) (the values should be 4,5,2)
print(" b[0,0] = ",b[0,0], "\n", "b[0,1] = ",b[0,1], "\n", "b[1,1] = ",b[1,1])



# #### 4. 
# #### (1) Create a matrix a, which is all 0, of size 3x3
'''
matrix_a = np.array([[0,0,0], [0,0,0], [0,0,0]]) => This works but numpy has a more concise way
'''
''' Better way '''
matrix_a = np.zeros((3,3))


# #### (2) Create a matrix b, which is all 1, of size 4x5
''' matrix_b = np.array([[1,1,1,1,1], [1,1,1,1,1], [1,1,1,1,1], [1,1,1,1,1]]) => This works as well but numpy again has a more concise way'''
''' Better way '''
matrix_b = np.ones((4,5))
# #### (3) Create a unit matrix c, of size 4x4
''' unit_matrix_c = np.array([
    [1,0,0,0],
    [0,1,0,0],
    [0,0,1,0],
    [0,0,0,1]
    ]) ==> This is correct but there is a more concise verion using numpy with the eye funciton
'''
''' unit_matrix_c = np.eye((4,4)) => this is wrong because is for non-square cases'''
''' Correct version/Better way'''
unit_matrix_c = np.eye(4) # for identity matrix
# #### (4) Create a random matrix d, of size 3x2
''' np.random.rand(3,2) => Will generate 3x2 matrix with random floats between 0 and 1
    np.random.randin(0, 10, (3,2)) => Will generate 3x2 matrix with random integers between 0 and 9
'''
random_matrix_d = np.random.rand(3,2)




# #### 5. Create an array a and initialize as [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]].
''' array_a = np.array([
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12]
    ]) ==> This is one way to do it but nunmpy gives the ability using functions: arange and reshape
'''
''' Better Way (Avoids manual typing)'''
array_a = np.arange(1,13).reshape(3,4) # arange will create [1,2,3, ... ,13] and then reshape will form the matrix with 3 rows and 4 columns

# #### (1) Print a
print("Array a: ", array_a)
# #### (2) Put the 0th and 1st rows, 2nd and 3rd columns of  array a into  array b, then print b.

array_b = array_a[0:2, 2:4] # => array[row_slice, col_slice] => selecting a submatrix
''' array_b will be --> [3,4]
                        [7,8]
'''
# print('array_b = ', array_b) # Printing just to verify if I sliced correct!
# #### (3) Print b(0,0)
print('b(0,0) = ', array_b[0,0])





# #### 6. Put all the elements of the last two rows of array a (question 5) into an new array c
array_c = array_a[1:3, 0:4] # array[row_slice, col_slice]
''' array_c will be --> [5,6,7,8]
                        [9,10,11,12]
'''
# #### (1) Print c
print("Array c = ", array_c)
# #### (2) Print the last element of the first row in c (hint: Use -1 for the last element)
print('Last element of the first row in c: ', array_c[0,-1]) # -1 is the last column






# ###  Array arithmetical operation in numpy

# #### 7. 
# #### (1) Create  an array x and initialize as [[1, 2], [3, 4]], dtype=np.float64.
array_x = np.array([[1,2], [3,4]], dtype=np.float64) # Without the dtype=np.float64 it will initialize by default dtype=np.int64
# #### (2) Create  an array y and initialize as [[5, 6], [7, 8]], dtype=np.float64.
array_y = np.array([[5,6], [7,8]], dtype=np.float64)
# #### (3) Print x + y and np.add(x, y)
print('array_x + array_y = ', (array_x + array_y) )
print('np.add(array_x,array_y) = ', np.add(array_x, array_y))
# #### (4) Print x - y and np.subtract(x, y）
print('array_x - array_y = ', (array_x - array_y))
print('np.substract(array_x, array_y) = ', np.subtract(array_x, array_y))
# #### (5) Print x * y, np.multiply(x, y）and np.dot(x,y), and compare the results
print('array_x * array_y = ', (array_x * array_y))
print('np.multiply(array_x, array_y) = ', np.multiply(array_x, array_y))
print('np.dot(array_x, array_y) = ', np.dot(array_x, array_y))
'''
The comparison:
* or np.multiply => element-wise multiplication
np.dot => matrix multiplication (dot product)
'''
# #### (6) Print x / y and np.divide(x,y)
print('array_x / array_y = ', (array_x / array_y))
print('np.divide(array_x, array_y) = ', np.divide(array_x, array_y))
# #### (7) Print  the square of x (hint: np.sqrt())
print('square of array_x (using **) = ', array_x ** 2)
print('square of array_x (using np.square) = ', np.square(array_x))
# #### (8) Print x.dot(y) and np.dot(x,y)
print('array_x.dot(array_y) = ', array_x.dot(array_y)) 
print('np.dot(array_x, array_y) = ', np.dot(array_x, array_y))






# #### 8. sum (use the array x in question 7)
# #### (1) print the sum of x
print('sum of array_x using method sum = ', array_x.sum()) # This is using the method sum there is also one for numpy
print('sum of array_x using function np.sum = ', np.sum(array_x)) # Numpy sum function
# #### (2) print the sum of the rows of x  (hint: axis = 0)
print('sum of rows of array_x = ', np.sum(array_x, axis=0)) 
# #### (3) print the sum of the columns of x  (hint: axis = 1)
print('sum of columns of array_x = ', np.sum(array_x, axis=1))
'''
axis=0 => sums down the rows, giving a sum for each column

axis=1 => sums across the columns, giving a sum for each row
'''







# #### 9. mean (use the array x in question 7)
# #### (1) print the mean of x 
print("Mean of array_x with mean() = ", array_x.mean())
print("Mean of array_x = ", np.mean(array_x)) # using np.mean function
# #### (2) print the mean of the rows of x  (hint: axis = 0)
print('Mean of the rows of x: ', np.mean(array_x, axis= 0))
# #### (3) print the mean of the columns of x  (hint: axis = 1)
print('Mean of the columns of x: ', np.mean(array_x, axis=1))





# #### 10. Using the array x in question 7 to get the matrix transpose of x
print('Transpose of array_x = ', np.transpose(array_x))
''' There is a shortcut using .T '''
print('Transpose of array_x (shortcut .T) = ', array_x.T)





# #### 11. Get the index of the max elements in x in question 7 
np.argmax(array_x)
# #### (1) print the index of the max element of x 
print('Index of the max elements in x = ', np.argmax(array_x))
# #### (2) print the index of the max elementof in the rows of x  (hint: axis = 0)
print('Index of the max element of rows in array_x = ', np.argmax(array_x, axis=0))
# #### (3) print the index of the max elementof in the columns of x  (hint: axis = 1)
print('Index of the max element of columns in array_x = ', np.argmax(array_x, axis=1))






# #### 12. Plot 
# ####  axis X:  x = np.arange(0, 100, 0.1)    axis Y: y=x*x （hint: use  matplotlib.pyplot package）
import matplotlib.pyplot as plt
x = np.array(np.arange(0,100,0.1)) # can also do x = np.arange(0,100,0.1)
y = x*x

''' Adding enhancements for the graph Credits: https://www.geeksforgeeks.org/'''
plt.xlabel("X-axis")
plt.ylabel('Y-axis')
plt.title("12. Plot")

plt.plot(x,y)
plt.show() # to actually display the plot






# #### 13. Plot sin() and cos()   (hint: use np.sin(), np.cos() and matplotlib.pyplot package）
# #### (1) axis X: x = np.arange(0, 3 * np.pi, 0.1)   axis Y: y=sin(x)
x = np.arange(0, 3* np.pi, 0.1)
y = np.sin(x)

''' Adding enhancements for the graph Credits: https://www.geeksforgeeks.org/'''
plt.xlabel("X-axis")
plt.ylabel('Y-axis')
plt.title("13.1 Plot sin()")

plt.plot(x,y)
plt.show()
# #### (2) axis X: x = np.arange(0, 3 * np.pi, 0.1)   axis Y: y=cos(x)
x = np.arange(0, 3* np.pi, 0.1)
y = np.cos(x)

''' Adding enhancements for the graph Credits: https://www.geeksforgeeks.org/'''
plt.xlabel("X-axis")
plt.ylabel('Y-axis')
plt.title("13.2 Plot cos()")

plt.plot(x,y)
plt.show()

