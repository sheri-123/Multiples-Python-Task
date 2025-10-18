#Casting the variables
x=5
y="john"
print(x)
print(y)
#Now this print last one
x=4
x="sally"
print(x)
#This print the variable in string, floating, and integer
x=int(7)
y=float(4)
z=str(3)
print(x)
print(y)
print(z)
#This print the type of variable
x=5
y="Sheri"
print(type(x))
print(type(y))
#This show the we can use single or double qutes for string
x="Shaheryar"
y='Ali'
print(x)
print(y)
#Many values to multiples variables
x,y,z= "Black", "White", "Blue"
print(x)
print(y)
print(z)
#One value to multiple value
x=y=z="Orange"
print(x)
print(y)
print(z)
#Unpack the list
fruits=["apple", "banana", "mango"]
x,y,z=fruits
print(x)
print(y)
print(z)
#Plus two values
x=6
y=3
print(x+y)
#Analyze data type
a = 5
b = 2.5
c = "john"
d = 1j
e = ["apple", "banana", "mango"]
f = ("pen", "register", "pencil")
g = range(6)
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))
# convert from int to float
x = float (1)
#convert from float to int
y = int (2.8)
#convert from int to complex
z = complex(1)

print(x)
print(y)
print(z)
#Array in string
a = "Hello World!"
print(a[1])
#Length in string
a = "Hello World!"
print(len(a))
#Check string have or not
txt = "Life is too easy with Artificial Intelligence!"
print("Artificial" in txt)
#Use if statement
txt = "Life is too easy with Artificial Intelligence!"
if "Artificial" in txt:
    print("Yes, Artificial present in this text.")
#Use not in the statement
txt = "Life is too easy with Artificial Intelligence!"
if "Expensive" not in txt:
    print("No, Artificial present in this text.")

#slicing the string
x = "Hello World!"
print(x[2:7])
#Slice from the start
x = "Hello World!"
print(x[:5])
#Slice from the end
y = "Python Software House!"
print(y[3:])
#Negative Index
z = "Hello World!"
print(z[-5:-2])
#In uper case sensitive
a = "Hello World!"
print(a.upper())
#In lower case sensitive
a = "Hello World!"
print(a.lower())
#Removing white space
b = " Hello World! "
print(b.strip())
#Replace Word
c = "Hello World!"
print(c.replace("H" , "Y"))
#Split the strings
d = "Hello World!"
e = d.split("W")
print(e)
#Concatenation string
a = "Most"
b = "Welcome!"
c = a + b
print(c)
#Concatenation string with space
a = "Most"
b = "Welcome!"
c = a+ " " +b
print(c)
#String format
age = 23
txt = f"My name is john, i am {age}"
print(txt)
#Placeholder and modifiers
price = 60
txt = f"This book price is {price} dollars"
print(txt)
