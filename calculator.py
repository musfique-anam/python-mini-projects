#Python Code for Simple Arithmetic Calculator

def add(a,b):
    """Function to add two numbers"""
    return a+b

def sub(a,b):
    """Function to subtract two numbers"""
    return a-b

def mul(a,b):
    """Function to multiply two numbers"""
    return a*b

def div(a,b):
    """Function to divide two numbers"""
    if b == 0:
        return "Error"
    return a/b


def calculator():

    print("-----Simple Python Calculator-----")
    print("Select an operation: ")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiplication")
    print("4. division")

    while True:

        choice=input("Enter your choice: 1,2,3,4 or q to quit:  ")

        if choice.lower() == 'q':
            print("Exiting the calculator!")
            break

        try:    
            if choice in ('1','2','3','4'):
                num1=float(input("Enter your first number:"))
                num2=float(input("Enter your second number:"))

        except ValueError:
            print("Invalid Input! Enter numeric value please!")
            continue

        if choice =='1':
            print(f"{num1} + {num2} = {add(num1,num2)}")

        elif choice =='2':
            print(f"{num1} - {num2} = {sub(num1,num2)}")

        elif choice =='3':
            print(f"{num1} X {num2} = {mul(num1,num2)}")

        elif choice =='4':
            result=div(num1,num2)

            if result == "Error":
                print(result)
            else:
                print(f"{num1} / {num2} = {result}")

        else :
            print("Invalid Input!")


#Run the calculator function
calculator()

# """ --> Docsting can be printed(with multiline) if stored in a variable