def table():
    number = int(input("Enter a number: "))
    
    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")


while True:
    table()  # show table first
    
    continue_table = input("Do you want to see another table? (y/n): ").lower()
    
    if continue_table == 'y':
        continue   # repeat loop
    
    elif continue_table == 'n':
        print("Exit the program.")
        break      # exit loop
    
    else:
        print("Invalid input. Please enter 'y' or 'n'.")