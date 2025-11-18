import numpy as np

def matrix_calculator():
    print("Matrix Calculator")
    print("=================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Inverse")
    
    choice = int(input("Enter your choice (1-6): "))
    
    if choice in [1, 2, 3]:
        r = int(input("Enter number of rows: "))
        c = int(input("Enter number of columns: "))
        print("Enter elements for Matrix A:")
        A = np.array([list(map(float, input().split())) for _ in range(r)])
        print("Enter elements for Matrix B:")
        B = np.array([list(map(float, input().split())) for _ in range(r)])
        
        if choice == 1:
            print("Result:\n", A + B)
        elif choice == 2:
            print("Result:\n", A - B)
        elif choice == 3:
            print("Result:\n", np.dot(A, B))
    
    elif choice == 4:
        r = int(input("Enter number of rows: "))
        c = int(input("Enter number of columns: "))
        print("Enter elements for Matrix:")
        A = np.array([list(map(float, input().split())) for _ in range(r)])
        print("Transpose:\n", A.T)
    
    elif choice == 5:
        print("Enter a square matrix:")
        n = int(input("Enter order of matrix: "))
        A = np.array([list(map(float, input().split())) for _ in range(n)])
        print("Determinant:", np.linalg.det(A))
    
    elif choice == 6:
        print("Enter a square matrix:")
        n = int(input("Enter order of matrix: "))
        A = np.array([list(map(float, input().split())) for _ in range(n)])
        try:
            print("Inverse:\n", np.linalg.inv(A))
        except np.linalg.LinAlgError:
            print("Matrix is singular, inverse does not exist.")
    
    else:
        print("Invalid choice!")

matrix_calculator()