# try:
#     a = int(input("Enter the Number:"))
#     if a < 10:
#         print("The Number is Smaller than 10!")
#     elif a > 10:
#         print("The Number is larger than 10!")
#     else:
#         print("Something Went Wrong!")
# except ValueError:
#     print("Invalid input. Please Enter a valid Number!")


#Another Method use while loop
while True:
        #Take input from the user
        user_input = int (input("Enter the Number (or enter -1 for exit):"))
        #Exist condition
        if user_input == -1:
            print("Existing the program. Goodbye!")
            break
        #Use if else condition 
        if user_input < 10:
            print("The input Number is Smaller!")
        elif user_input > 10:
            print("The input Number is Larger!")
        else:
            print("The input Number is Equal to 10!")
   


        i = 1
        while i < 11:
            print(f"{user_input}*{i} = {user_input * i}")
            i += 1 