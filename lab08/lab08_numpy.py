import numpy as np
hours = np.arange(0, 22, 3)          
line = np.linspace(0, 1, 5)          
zeros = np.zeros(6, dtype=int)       
unknown_table = np.full((2, 3), -1)  
identity = np.eye(3)                 



print("hours:", hours)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)
print("hours.shape:", hours.shape)
print("hours.ndim:", hours.ndim)
print("hours.size:", hours.size)
print("hours.dtype:", hours.dtype)
print("третий элемент:", hours[2])
print("последний элемент:", hours[-1])
print("элементы с индексами 2-5:", hours[2:6])
print("каждый второй элемент:", hours[::2])
print("массив в обратном порядке:", hours[::-1])


temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("temperatures.shape:", temperatures.shape)
print("temperatures.ndim:", temperatures.ndim)
print("temperatures.size:", temperatures.size)
print("вторая строка, третий столбец:", temperatures[1, 2])
print("первая строка:", temperatures[0])
print("последний столбец:", temperatures[:, -1])
print("первые две строки без первого столбца:\n", temperatures[:2, 1:])
central = temperatures[:2, 1:3]
print("центральный фрагмент 2x2:\n", central, "shape:", central.shape)
matrix = np.arange(1, 26).reshape(5, 5)
print("matrix:\n", matrix)
first_three = matrix[:3]
print("первые три строки:\n", first_three, "shape:", first_three.shape)
last_two = matrix[-2:]
print("последние две строки:\n", last_two, "shape:", last_two.shape)
first_two_columns = matrix[:, :2]
print("первые два столбца:\n", first_two_columns, "shape:", first_two_columns.shape)
fragment = matrix[1:4, 2:5]
print("строки 1-3, столбцы 2-4:\n", fragment, "shape:", fragment.shape)
corner = matrix[-2:, -2:]
print("угловой блок 2x2:\n", corner, "shape:", corner.shape)
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
print("vector после vector[1:4] = 0:", vector)
small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9
print("small_matrix:\n", small_matrix)
changed_hours = hours.copy()
changed_hours[2:5] = 99   
changed_hours[::2] = -1   
print("changed_hours:", changed_hours)
print("hours (исходный):", hours)
changed_matrix = matrix.copy()
changed_matrix[1, :] = 0     
changed_matrix[:, -1] = -1   
changed_matrix[1:4, 1:4] = 100  
print("changed_matrix:\n", changed_matrix)
print("matrix (исходная):\n", matrix)
numbers = np.arange(0, 12)
table = numbers.reshape(3, 4)
transposed = table.T
print("numbers.shape:", numbers.shape)
print("table.shape:", table.shape)
print("transposed.shape:", transposed.shape)