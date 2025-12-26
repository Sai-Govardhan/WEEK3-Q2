import numpy as np

# Create a 2D array
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# Display the array
print("Original array:")
print(arr)
print("rows and coloumns in 2d array : ",arr.shape)
print("size of 2D array : ",arr.size)


# Indexing
print("Indexing:")
print("Element at row 1, column 2 (index (1,2)):", arr[1, 2])
print("Entire second row:", arr[1, :])
print("Entire third column:", arr[:, 2])

# Slicing
print("Slicing:")
print("First two rows and first two columns:")
print(arr[:2, :2])
print("Every other row and every other column:")
print(arr[::2, ::2])

# Basic matrix operations
print("Basic Matrix Operations:")
arr2 = np.array([[9, 8, 7], [6, 5, 4], [3, 2, 1]])
print("Array 2:")
print(arr2)
print("rows and coloumns in 2d array : ",arr2.shape)
print("size of 2D array : ",arr2.size)

print("Element-wise addition:")
print(arr + arr2)
print("Matrix multiplication (dot product):")
print(np.dot(arr, arr2))
print("Transpose of array:")
print(arr.T)