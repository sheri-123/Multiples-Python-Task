#Create a class
class MyClaas:
    x = 5
print(MyClaas)
#Create a object
class MyClass:
    x = 5
p1 = MyClaas()
print(p1.x)
#The _init_ () function
class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
p1 = person("Sheri", 23)
print(p1.name)
print(p1.age)
#The _str_ () function
class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return f"{self.name}({self.age})"
p1 = person("Sheri", 23)
print(p1)
#Object method
class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def myfunc(self):
        print("Hello my name is " + self.name)
p1 = person("Sheri", 23)
p1.myfunc()
#If you change the keyword self check it runs
class person:
    def __init__(myobject, name, age):
        myobject.name = name
        myobject.age = age
    def myfunc(abc):
        print("Hello my name is " + abc.name)
p1 = person("Sheri", 23)
p1.myfunc()
#Modify object properties
class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def myfunc(abc):
        print("helo my name is " + abc.name)
p1 = person("Sheri", 23)
p1.age = 30
print(p1.age)
