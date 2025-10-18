a = input(" Enter Your First Name:")
b = input("Enter Your Last Name:")
class person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
        print(f"Your Full Name is: {fname} {lname}")
p1 = person(a,b)

#From user input use also function
a = input(" Enter Your First Name:")
b = input("Enter Your Last Name:")
class person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
    def myfunc(self):
        print(f"Your Full Name is: {self.fname} {self.lname}")
p1 = person(a,b)
p1.myfunc()


