#Use while loop
i = 1
while i < 6:
    print(i)
    i += 1
#Use break statement
i = 1
while i < 6:
    print(i)
    if(i == 3):
        break
    i += 1
#Use countinue statement
i = 0
while i < 6:
    i += 1
    if(i == 3):
        continue
    print(i)
#Use the else statement with whilw loop
i = 1
while i < 6:
    print(i)
    i += 1
else:
    print("i is no longer less than 6")

#Use the for loop
fruits = ["Apple", "Banana", "Orange"]
for x in fruits:
    print(x)
#Use break statement in for loop
fruits = ["Apple", "Banana", "Orange"]
for x in fruits:
    print(x)
    if x == "Banana":
        break
#Use break statement in for loop for exit loop
fruits = ["Apple", "Banana", "Orange"]
for x in fruits:
    if x == "Banana":
        break
    print(x)
#Use continue statment in for loop
fruits = ["Apple", "Banana", "Orange"]
for x in fruits:
    if x == "Banana":
        continue
    print(x)
#Use the range() keyword
for x in range(6):
    print(x)
#Use the range() keyword and pass keyword
for x in range(2 , 6):
    print(x)
#Use the range() keyword and increment with 3
for x in range(2, 30, 3):
    print(x)
#Use the range() keyword with else statement
for x in range(6):
    print(x)
else:
    print("Loop finally finished!")
#Use the range() keyword with else and continue statement 
for x in range(6):
    if x == 3:
        break
    print(x)
else:
    print("Loop finally finished!")
#Nested loop
adj = ["red", "big", "tasty"]
fruits = ["Apple", "Banana", "Orange"]
for x in adj:
    for y in fruits:
        print(x,y)
        




