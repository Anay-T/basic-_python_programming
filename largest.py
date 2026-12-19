M1 =int(input("ENTER FIRST NUMBER:"))
M2 =int(input("ENTER SECOND NUMBER:"))
M3 =int(input("ENTER THIRD NUMBER:"))
if M1>=M2 and M1>=M3:
    largest = M1
elif M2>=M1 and M2>=M3:
    largest = M2
else:
    largest = M3
print("LARGEST NUMBER IS:",largest)