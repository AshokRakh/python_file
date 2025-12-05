import numpy as np
import pandas as pd
from duckdb.duckdb import append

# # Print NumPy version
# print("NumPy version:", np.__version__)
#

# # Create arrays
arr1 = np.array([1, 2, 3, 4, 5])  # 1D array
# print("1D Array:", arr1)
#
# arr2 = np.array([[1, 2, 3], [4, 5, 6]])  # 2D array
# print("2D Array:\n", arr2)
# # # Array attributes
# print("Array shape:", arr2.shape)
# print("Array dimensions:", arr2.ndim)
# print("Number of elements:", arr2.size)
# print("Data type:", arr2.dtype)
# print("Item size (bytes):", arr2.itemsize)
# print("Array data:\n", arr2.data)

# arr2 = np.array([[1, 2, 3], [4, 5, 6]])  # 2D array
# print("2D Array:\n", arr2)
# # # Indexing and slicing
# print("Element at (0,1):", arr2[0, 1])
# print("First row:", arr2[0, :])
# print("Second column:", arr2[:, 1])
# print("Subarray:\n", arr2[0:2, 1:3])

# df = pd.read_csv(r'C:\Users\Ashok\Desktop\data analysis\Hotel Reservation\Hotel Reservations.csv')
# #print(df)
# df=np.matrix(df)
#
# aa=df[0:5000,0:18]
# print(aa)
# print(np.shape(aa))
#
# arr3 = np.zeros((3,5))  # Array of zeros
# print("Zeros array:\n", arr3)
# #
# arr4 = np.ones((2, 4))  # Array of ones
# print("Ones array:\n", arr4)
#
# arr5 = np.full((2, 2), 5)  # Constant array
# # print("Full array:\n", arr5)
# arr6 = np.eye(6)  # Identity matrix
# print("Identity matrix:\n", arr6)
#
#
# arr7 = np.random.random((2,2))  # Random array
# print("Random array:\n", arr7)

# arr8 = np.arange(0, 10, 2)  # Array with range
# print("Arange array:", arr8)
#
# arr9 = np.linspace(0, 1, 5)  # Evenly spaced numbers
# print("Linspace array:", arr9)


#
#
#
# # # Boolean indexing
# bool_arr = arr1 > 2
# print("Boolean mask:", bool_arr)
# print("Filtered array:", arr1[bool_arr])
#
#
# # Basic math operations
# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])
#
# print("Addition:", a + b)
# print("Subtraction:", a - b)
# print("Multiplication:", a * b)
# print("Division:", b / a)
# print("Exponentiation:", a ** 2)
# print("Dot product:", np.dot(a, b))
# print("Square root:", np.sqrt(a))
# print("Exponential:", np.exp(a))
# print("Logarithm:", np.log(a))
# print("Trigonometric sine:", np.sin(a))
#
# # Aggregation functions
# arr = np.array([[1, 2, 3], [4, 5, 6]])
#
# print("Sum:", np.sum(arr))
# print("Sum along axis 0:", np.sum(arr, axis=0))
# print("Sum along axis 1:", np.sum(arr, axis=1))
# print("Mean:", np.mean(arr))
# print("Standard deviation:", np.std(arr))
# print("Variance:", np.var(arr))
# print("Minimum:", np.min(arr))
# print("Maximum:", np.max(arr))
# print("Index of min:", np.argmin(arr))
# print("Index of max:", np.argmax(arr))
#

#print(np.round(12.4))
# print("Floor:", np.floor(arr))
# print("Ceil:", np.ceil(arr))
# print("Round:", np.round(arr))
# print("Absolute:", np.abs(np.array([-1, -2])))
# print("Sign:", np.sign(np.array([-5, 0, 5])))
#
# ## 14. Set Operations
#
# a = np.array([1, 2, 3, 4, 5])
# b = np.array([3, 4, 5, 6, 7])
#
# print("Unique elements:", np.unique(a))
# print("Intersection:", np.intersect1d(a, b))
# print("Union:", np.union1d(a, b))
# print("Set difference:", np.setdiff1d(a, b))
# print("Set XOR:", np.setxor1d(a, b))
#
# Random number generation
# print("Random float:", np.random.rand())
# print("Random array:\n", np.random.rand(2, 3))
# print("Random integers:", np.random.randint(0, 10, 5))
# print("Normal distribution:", np.random.normal(0, 1, 5))
# print("Shuffled array:", np.random.permutation([1, 2, 3, 4, 5]))
#

#append data for list
# aa=5,6,8,0,45,4,6,77,5,8
# a=[]
# for i in aa:
#     a.append(i)
#     print(a)

