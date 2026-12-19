def area(r1):
    area = 3.14 * r1 * r1
    print("AREA OF CIRCLE :",area)
r1 = float(input("ENTER RADIUS OF CIRCLE:"))
area(r1)



def area(l2 , b2):
    area = l2 * b2
    print("AREA OF RECTANGLE:",area)
l2 = float(input("ENTER LENGTH OF A REACTANGLE"))
b2  = float(input("ENTER BREDTH OF A RECTANGLE"))
area(l2 , b2)



def area(h3 , b3):
    area = 0.5 * b3 * h3
    print("AREA OF A TRIANGLE:",area)
h3 = float(input("ENTER HEIGHT OF A TRIANGLE:"))
b3 = float(input("ENTER BASE OF A TRIANGLE:"))
area(h3 , b3)