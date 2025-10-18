# Start an infinite loop to continuously ask for user input
while True:
    # Take input from the user
    num = input("Enter a number (or 'exit' to quit): ")
    
    # Exit condition
    if num.lower() == 'exit':
        print("Exiting the program.")
        break
    
    # Try converting the input to an integer
    try:
        num = int(num)
        
        # Check if the number is even or odd
        if num % 2 == 0:
            print(f"{num} is an even number.")
        else:
            print(f"{num} is an odd number.")
    
    # Handle invalid input (if the user enters a non-integer)
    except ValueError:
        print("Please enter a valid number.")
