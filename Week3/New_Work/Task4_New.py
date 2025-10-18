# try:
#     a = int(input("Enter the Number: "))
#     if a < 10:
#         print("The Given Number is Smaller! ")
#     elif a > 10:
#         print("The Given Number is Larger! ")
#     else:
#         print("Something Went Wrong!")
#     i = 1
#     while i < 11:
#         print(f"{a} * {i} = {a * i}")
#         i += 1

# except ValueError:
#     print("Invalid Value. Please Enter a Valid Number!")




# Use another method use while loop for code not exist

while True:
    # Take input from the user
    user_input = int(input("Enter the Number (or enter -1 for exist--):"))
    #Exist Condition
    if user_input == -1:
        print("Exist from the Program. GoodBye!")
        break
    #Use if else condition
    if user_input < 10:
        print("The Given Number is Smaller! And also print the Table this Number.")
    elif user_input > 10:
        print("The Given Number is Greater! And also print the Table this Number.")
    else:
        print("The Input Number is equal to 10!")


    i = 1
    while i < 11:
        print(f"{user_input} * {i} = {user_input * i}")
        i += 1

