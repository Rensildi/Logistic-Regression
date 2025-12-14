#!/usr/bin/env python
# coding: utf-8

# # practice using pandas

#  

# ###  Series and DataFrame

# #### 1. Import padas package

# In[ ]:
import pandas as pd




# #### 2. Create  a pandas series s as [4,5,6]. 
# #### (1) Print s.
# #### (2) Print the type of s.
# #### (3) Print the shape of s.

# In[ ]:
''' 
Series is like a single column of data, can be created one from a list
Something that I learned is that if you write pd.Series(4,5,6) it makes Python think you are passing 3 separate arguments instead of one list
'''
s = pd.Series([4,5,6])




# In[ ]:
print('s = \n', s)




# In[ ]:
'''
pandas does not have any pd.type() function so the built in functino of Python should be used

dtype is datatype so if s.dtype will show what data is inside (learned from numpy)
'''
print('Type of s = ', type(s))




# In[ ]:
'''
again, pd.shape does not exit in pandas and numpy .shape is attribtue of the object itslef
'''
print('Shape of s = ', s.shape)




# ##### 3. Create  a DataFrame d based on the given dict. 
# #### (1) Print the shape of d.
# #### (2) Print the type of values in d.
# #### (3) Print the index of d.
# #### (4) Print the columns of d.
# #### (5) Print the symmary of d (use function descibe()).

# In[1]:


dic = {
        'name':['Andy','James','Lucy'],
        'age':[18,20,22],
        'gender':['male','male','female'] 
       }


# In[ ]:
'''
Dataframe is a table like: rows and columns
'''
d = pd.DataFrame(dic) # Dataframe d
print('Dataframe d: \n', d)




# In[ ]:
print('Shape of d: ', d.shape) # shape will alwasy show (rows, columns)





# In[ ]:
'''
When there is more than one value in the dataframe, using .dtypes will show all of them 
'''
print('Type of values(s) in d: \n', d.dtypes)




# In[ ]:
'''Every dataframe has an index it will represent the rows strating from 0 just like a .csv table '''
print('The index of d: ', d.index)



# In[ ]:
'''
where d = pd.DataFrame(dic)
By default d.describe() only looks at numeric columns
d.describe(include='object') => Will include summarizaion of string/object columns 
'''
print('Summar of d: \n', d.describe())




# #### 4. Select data in DataFrame.
# #### (1) Select and print one column (name) from prvious DataFrame d.
# #### (2) Select and print the first two rows from  d.
# #### (3) Select and print the first two columns from d.

# In[ ]:
print('column name of dataframe d: ', d['name'])




# In[ ]:
print('first two rows of dataframe d: \n', d.head(2))




# In[ ]:
'''
Using iloc will help for the position based selection
d.iloc[rows, columns]
d.iloc[:, 0:2] => : -> will show all rows, and 0:2 -> will show the first coulmn (0), and the second column (2-1=1)
'''
print('first two columns of dataframe d: \n', d.iloc[:,0:2])




# #### 5 Read csv file. 
# #### (1) Read salary.csv file using read_csv() fucntion.

# In[ ]:
'''
Created a file myself salary.csv since i did not found file in the zip folder I downloaded from the canvas

will call it salary_csv to make it easier to myself for problem 6
'''
salary_csv = pd.read_csv(r"C:\Users\rkala\OneDrive\Desktop\Masters - AI Algorithms & Systems\CSC 5825 - Intro to Machine Learning\Assignments\Homework1\CSC5825 HW1\salary.csv")




# #### 6. Plot DataFrame. 
# #### (1) Improt plot pacakge. 
# #### (2) Plot Salary in data from question 5. 

# In[2]:
import matplotlib.pyplot as plt


# In[ ]:
'''
Will adda  title and as well labels for the axes. Credits: https://www.geeksforgeeks.org/
'''
plt.title('Salary Plot')
plt.xlabel('X')
plt.ylabel('Salary')
plt.plot(salary_csv['Salary'])




# In[ ]:
plt.show()




# %%
