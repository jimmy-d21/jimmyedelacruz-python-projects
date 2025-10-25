

# funtion to calculate the perimiter
def calculate_perimeter():
    length = float(input("Please enter the length: "))
    width = float(input("Please enter the width: "))
    perimeter = 2 * (length + width)
    print(f"Perimeter: {perimeter}")
    # inline conditional
    print(f"{'Perimeter is more than 100' if perimeter > 100 else 'Perimeter is less than or equal to 100'}")


# choice the project
def choice_project(choice):

    if choice == 1:
        calculate_perimeter()
    else:
        print("Thank you!")
        exit()


# start the program
def start_program():
    print("Python list choices: ")
    print("1. Perimeter of a Rectangle")
    print("2. Area of a Triangle")
    print("3. PEMDAS Expression")
    print("4. Speed Calculator")
    print("5. Shopping Discount")
    print("6. Grade Evaluator")
    print("7. BMI Calculator")
    print("8. Electricity Bill Estimator")
    print("9. Math Expression")
    print("10. Voting Eligibility")
    print("0. Exit")

    choice = int(input("Please select number: "))

    choice_project(choice)


# call it for starting the program
start_program()
