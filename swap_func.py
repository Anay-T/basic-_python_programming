def swap(x1 , x2):
    print("before swapping:",x1 , x2)
    x1 , x2 = x2 , x1
    print("after swapping:",x1 , x2)
x1 = int(input("enter first number:"))
x2 = int(input("enter second number:"))
swap(x1 , x2)
