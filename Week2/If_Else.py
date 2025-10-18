#Use if condition
a = 100
b = 77
if a > b:
    print("a is greater than b")
#Use elif condition
a = 77
b = 77
if a > b:
    print("a is greater than b")
elif a == b:
    print("a and b are equals")
#Use else condition
a = 100
b = 77
if b > a:
    print("a is greater than b")
elif a == b:
    print("a and b are equals")
else:
    print("b is greater than a")
#Use the keyword and
a = 300
b = 200
c = 400
if a > b and c > a:
    print("Both conditions are true!")
#Use the keyword or
a = 300
b = 200
c = 400
if a > b or a > c:
    print("At least one statement is true!")
#Use the keyword not
a = 200
b = 300
if not a > b:
    print("a is not greater than b")
#Nested if statement
x = 43
if x > 10:
    print("Yes! Above ten.")
    if x > 20:
        print("Yes! Also above 20.")
    else:
        print("No! Above 20.")