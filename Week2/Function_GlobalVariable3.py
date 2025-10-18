#difference between global variable and global keyword
x = "Awesome"

def myfunc():

    x = "Fantastic"
    print("Python is " +x)
myfunc()

print("Python is " +x)