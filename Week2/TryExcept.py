try:
    print(x)
except:
    print("An exception error ocurred!")

#NameError Code
try: 
    print(x)
except NameError:
    print("Variable x is not defined!")
except:
    print("Something else went wrong!")

#use the try except and else
try:
    print("Hello")
except:
    print("Something went wrong!")
else:
    print("Nothing went wrong!")

#use the try except and finally
try:
    print(x)
except:
    print("Something went wrong!")
finally:
    print("The try except is finished!")

#User input
username = input("Enter Username:")
print("Username is: " +username)