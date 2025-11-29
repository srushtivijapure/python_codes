def create_matrix(rows, cols):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            element = float(input(f"Enter element at position ({i+1},{j+1}): "))
            row.append(element)
        matrix.append(row)
    return matrix

def print_matrix(matrix):
    for row in matrix:
        print(row)

def add_matrices(matrix1, matrix2):
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] + matrix2[i][j])
        result.append(row)
    return result

def subtract_matrices(matrix1, matrix2):
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] - matrix2[i][j])
        result.append(row)
    return result

def multiply_matrices(matrix1, matrix2):
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix2[0])):
            sum = 0
            for k in range(len(matrix2)):
                sum += matrix1[i][k] * matrix2[k][j]
            row.append(sum)
        result.append(row)
    return result

def divide_matrices(matrix1, matrix2):
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] / matrix2[i][j])
        result.append(row)
    return result

# Input matrix dimensions
rows = int(input("Enter the number of rows: "))
cols = int(input("Enter the number of columns: "))

# Create matrices
print("Enter elements for first matrix:")
matrix1 = create_matrix(rows, cols)

print("\nEnter elements for second matrix:")
matrix2 = create_matrix(rows, cols)

# Perform operations
print("\nFirst matrix:")
print_matrix(matrix1)

print("\nSecond matrix:")
print_matrix(matrix2)

print("\nAddition of the matrices:")
print_matrix(add_matrices(matrix1, matrix2))

print("\nSubtraction of the matrices:")
print_matrix(subtract_matrices(matrix1, matrix2))

print("\nMultiplication of the matrices:")
print_matrix(multiply_matrices(matrix1, matrix2))

print("\nDivision of the matrices:")
print_matrix(divide_matrices(matrix1, matrix2))
