class student():
    def data(self):
        self.roll=int(input("ENTER ROLL NUMBER:"))
        self.name=input("ENTER NAME:")
        self.marks=int(input("ENTER MARKS:"))

    def display(self):
        print("ROLL NUMBER OF STUDENT:",self.roll)
        print("NAME OF STUDENT:",self.name)
        print("MARKS OF STUDENT:",self.marks)

s=student()
s.data()
s.display()