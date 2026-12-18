
import numpy as np
a = np.array([[101, 202, 303],
              [404, 505, 606],
              [707, 808, 909]])
print("2D Array:")
print(a)
print("Element at first row, first column:", a[0, 0])
print("Element at second row, third column:", a[1, 2])
print("First row:", a[0])
print("Second column:", a[:, 1])
print("First two rows:")
print(a[:2])
print("First two rows and first two columns:")
print(a[:2, :2])
