import Calculator_art

def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1 + n2

def multiply(n1, n2):
    return n1 + n2

def divide(n1, n2):
    return n1 / n2

operation = {"+" : add,
             "-" : sub,
             "*" : multiply,
             "/" : divide}


def calculation():
    over = False
    print(Calculator_art.logo)
    num1 = float(input("Enter the first number: "))
    while not over:
        for key in operation:
            print(key)
        choose_operation = (input("Choose the operation to perform: "))
        num2 = float(input("Enter the second number: "))
        result = operation[choose_operation](num1, num2)
        print(f"{num1} {choose_operation} {num2} = {result}")
        decide = input("Do you want to continue with this result type'yes'"
                       "or start a new calculation type 'no': ").lower()
        if decide == "no":
            over = True
            print("\n" * 50)
            calculation()
        else:
            num1 = result

calculation()