year=int(input("ENTER YEAR:-"))

if year%400==0:
    print("THE YEAR IS LEAP YEAR!!")

elif year%100==0:
    print("THE YEAR IS NOT LEAP YEAR!!")

elif year%4==0:
    print("THE YEAR IS LEAP YEAR!!")

else:
    print("THE YEAR IS NOT LEAP YEAR!")