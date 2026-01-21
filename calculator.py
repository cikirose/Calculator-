# This function adds two numbers
def add(x, y):
    return x + y

# This function subtracts two numbers


def subtract(x, y):
    return x - y

# This function multiplies two numbers


def multiply(x, y):
    return x * y

# This function divides two numbers


def divide(x, y):
    return x / y


print("Izaberi operaciju.")
print("1.Sabiranje (+)")
print("2.Oduzimanje (-)")
print("3.Mnozenje (*)")
print("4.Delenje (/)")


while True:
    # take input from the user
    choice = input("Izaberi operaciju (1/2/3/4): ")

    # check if choice is one of the four options
    if choice in ('1', '2', '3', '4', ):
        try:
            num1 = float(input("Unesite prvi broj: "))
            num2 = float(input("Unesite drugi broj: "))
        except ValueError:
            print("Pogresno. Niste uneli broj")
            continue

        if choice == '1':
            print(num1, "+", num2, "=", add(num1, num2))

        elif choice == '2':
            print(num1, "-", num2, "=", subtract(num1, num2))

        elif choice == '3':
            print(num1, "*", num2, "=", multiply(num1, num2))

        elif choice == '4':
            print(num1, "/", num2, "=", divide(num1, num2))

            break

        # check if user wants another calculation
        # break the while loop if answer is no
        next_calculation = input("Sledeci proračun? (da/ne): ")
        if next_calculation == "ne":
            print("Pozdrav!")
            break

    else:
        print("Greska. Pogresan unos")
