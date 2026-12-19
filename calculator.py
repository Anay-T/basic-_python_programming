class calculator():
    def add(self,a,b):
        return a + b
    def subtract(self,a,b):
        return a - b
    def multiply(self,a,b):
        return a * b
    def divide(self,a,b):
        if b==0:
            return"ther is error in input"
        else:
            return a / b
a=int(input("ENTER FIRST NUMBER:"))
b=int(input("ENTER SECOND NUMBER:"))
calc=calculator()
print("ADDITION:-",calc.add(a,b))
print("SUBTRACTION:-",calc.subtract(a,b))
print("MULTIPLY:-",calc.multiply(a,b))
print("DIVISION:-",calc.divide(a,b))