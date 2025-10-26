def calculate():

    operation = input('''
Please type the math operation you would like to complete:
+ or addition for Addition
- or subtraction for Subtraction
* or multiplication for Multiplication
/ or division for Division
''').strip().lower()

    try:
        number_1 = float(input("Please enter the first number: "))
        number_2 = float(input("Please enter the second number: "))
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        return calculate()

    if operation in ['+', 'addition']:
        print(f"{number_1} + {number_2} = {number_1 + number_2}")

    elif operation in ['-', 'subtraction']:
        print(f"{number_1} - {number_2} = {number_1 - number_2}")

    elif operation in ['*', 'multiplication']:
        print(f"{number_1} * {number_2} = {number_1 * number_2}")

    elif operation in ['/', 'division']:
        if number_2 == 0:
            print("Cannot divide by zero!")
        else:
            print(f"{number_1} / {number_2} = {number_1 / number_2}")

    else:
        print("You have entered a wrong math operator!")

    again()


def again():
    calculation_again = input('''
Do you want to calculate again?
Type Y for Yes or N for No: ''').strip().upper()

    if calculation_again == 'Y':
        calculate()
    elif calculation_again == 'N':
        print(" Bye Bye, thanks for coming!")
    else:
        print("Invalid choice, please try again.")
        again()


calculate()
