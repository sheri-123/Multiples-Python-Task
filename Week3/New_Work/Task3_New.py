fname = input("Enter Your First Name: ")
lname = input("Enter Your Last Name: ")
class person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
        print(f"Your Full Name is: {fname} {lname}")
p1 = person(fname,lname)
