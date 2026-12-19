n=int(input("ENTER A NUMBER:"))
original = n
rev=0
while n > 0:
    digit= n % 10
    rev = rev * 10 + digit
    n = n // 10
if original == rev:
    print("THE GIVEN NUMBER IS PALINDROME!")
else:
    print("THE GIVEN NUMBER IS NOT PALINDROME!  ")