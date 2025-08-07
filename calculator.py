def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    if n2 == 0:
        return "Division by zero is not allowed."
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculate():
    n1 = float(input("Enter your first number: "))
    
    while True:
        operation = input("Enter the symbol of your operation: ( +, -, *, / ) ")
        n2 = float(input("Enter your next number: "))

        if operation in operations:
            function = operations[operation]
            result = function(n1, n2)
            print(f"{n1} {operation} {n2} = {result}")
        else:
            print("Invalid operation.")
            continue

        question = input("Do you want to continue calculating with the result? Type 'yes' or 'no': ").lower()
        if question == "yes":
            n1 = result  
        else:
            print("Goodbye!")
            print("\n" * 100)
            break

calculate()
