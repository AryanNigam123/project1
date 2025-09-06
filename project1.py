import numpy as np

def matrix_input(name):
    """Takes matrix input from user."""
    r = int(input(f"\nEnter number of rows for Matrix {name}: "))
    c = int(input(f"Enter number of columns for Matrix {name}: "))
    print(f"Enter the elements of Matrix {name}, row-wise separated by space:")

    data = []
    for i in range(r):
        row_data = list(map(float, input(f"Row {i + 1}: ").split()))
        if len(row_data) != c:
            print("Error: Number of columns does not match! Please try again.")
            return None
        data.append(row_data)

    return np.array(data)


def main():
    print("=== Matrix Calculator using NumPy ===")
    print("Operations Available")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Inverse")
    print("7. Exit")

    while True:
        try:
            choice = int(input("\nEnter your choice: "))
        except ValueError:
            print("Invalid input! Please enter a number from 1 to 7.")
            continue

        if choice == 1:   # Addition
            A = matrix_input("A")
            B = matrix_input("B")
            if A.shape == B.shape:
                print("Result:\n", A + B)
            else:
                print("Error: Matrices must have the same shape for addition.")

        elif choice == 2:  # Subtraction
            A = matrix_input("A")
            B = matrix_input("B")
            if A.shape == B.shape:
                print("Result:\n", A - B)
            else:
                print("Error: Matrices must have the same shape for subtraction.")

        elif choice == 3:  # Multiplication
            A = matrix_input("A")
            B = matrix_input("B")
            if A.shape[1] == B.shape[0]:
                print("Result:\n", A @ B)
            else:
                print("Error: Matrix multiplication not possible (columns of A must equal rows of B).")

        elif choice == 4:  # Transpose
            A = matrix_input("A")
            print("Result:\n", A.T)

        elif choice == 5:  # Determinant
            A = matrix_input("A")
            if A.shape[0] == A.shape[1]:
                print("Result:\n", np.linalg.det(A))
            else:
                print("Error: Determinant is defined only for square matrices.")

        elif choice == 6:  # Inverse
            A = matrix_input("A")
            if A.shape[0] == A.shape[1]:
                try:
                    print("Inverse:\n", np.linalg.inv(A))
                except np.linalg.LinAlgError:
                    print("Error: Matrix is singular, inverse not possible.")
            else:
                print("Error: Inverse is defined only for square matrices.")

        elif choice == 7:  # Exit
            print("Exiting...")
            break

        else:
            print("Invalid choice, try again!")


if __name__ == "__main__":
    main()

     
    