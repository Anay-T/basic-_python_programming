def swap(a, b):
    print("Before swapping:", a, b)

    a, b = b, a

    print("After swapping:", a, b)


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

swap(a, b)