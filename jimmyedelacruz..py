# funtion to ask if you want to try again
def try_again(choice):
    again = input("Do you want to try again? (yes/no): ").lower()
    if again == "yes":
        choice_project(choice)
    else:
        print("Thank you!")


# Voting eligibility checker
def voting_eligibility_checker(choice):
    print("Voting Eligibility Checker.")
    birth_year = int(input("Enter birth year: "))
    age = 2025 - birth_year
    print(f"Your age: {age}")
    print("You are eligible to vote" if age >=
          18 else "You are not eligible to vote")

    # call it for ask to try again
    try_again(choice)


# Math expression
def math_expression(choice):
    print("Math expression.")
    x = float(input("Enter value for x: "))
    y = float(input("Enter value for y: "))
    z = float(input("Enter value for z: "))
    expression = x ** 2 + y / 2 - z * 3
    print(f"Expression result: {expression}")
    # Inline conditional
    print("Result is negative" if expression < 0 else "Result is positive")

    # call it for ask to try again
    try_again(choice)


# Electricity bill estimator
def electric_bill_estimator(choice):
    print("Electricity Bill Estimator.")
    kWh = float(input("Enter kWh used:"))
    rate = 11.25
    fixed_charge = 50
    bill = (kWh * rate) + fixed_charge
    print(f"Estimated bill: ₱{bill}")
    # Inline conditional
    print("Bill is over ₱1,000" if bill >
          1000 else "Bill is lower or equal ₱1,000")

    # call it for ask to try again
    try_again(choice)


# BMI calculator
def calculate_bmi(choice):
    print("BMI calculator")
    weight = float(input("Plase enter the weight (kg): "))
    height = float(input("Plase enter the height (m): "))
    bmi = weight / (height ** 2)
    print(f"BMI: {bmi}")
    # Inline conditional
    print(
        f"{'Underweight' if bmi < 18.5 else 'Normal weight' if bmi < 25 else 'Overweight' if bmi < 30 else 'Obese'}"
    )

    # call it for ask to try again
    try_again(choice)


# Basic grade evaluate
def grade_evaluate(choice):
    print("Basic grade evaluate.")
    first_subject = int(input("Please enter the first grade: "))
    second_subject = int(input("Please enter the second grade: "))
    third_subject = int(input("Please enter the third grade: "))
    total_avarage = (first_subject + second_subject + third_subject) / 3
    print(f"Total Average: {total_avarage}")
    # Inline conditional
    print(f"Congrats you passed!" if total_avarage >= 75 else "You failed!")

    # call it for ask to try again
    try_again(choice)


# funtion to calculate the Shopping discount
def shopping_discount(choice):
    print("Shopping Discount.")
    food = input("Please enter any food: ")
    quantity = float(input("Please enter quantity: "))
    price = float(input("Please enter the price: "))
    discount = 0.85  # 15% discount
    total = (quantity * price) * discount
    print(f"Thank you! for buyying {food} your total purchase {total}")
    # Inline conditional
    print(f"Discounted price is below 500" if total <
          500 else "Discounted price is above 500")

    # call it for ask to try again
    try_again(choice)


# funtion to calculate the calculate speed
def calculate_speed(choice):
    print("Calculate Speed.")
    distance = float(input("Please enter the distance : "))
    time = float(input("Please enter the time: "))
    speed = distance / time
    print(f"Speed: {speed}")
    # Inline conditional
    print(f"{'Speed is greater than 60' if speed > 60 else 'Speed is greater than or equal to 60'}")

    # call it for ask to try again
    try_again(choice)


# funtion for pemdas expression
def pemdas_expression(choice):
    print("PEMDAS Expression.")
    a = int(input("Enter value for a: "))
    b = int(input("Enter value for b: "))
    c = int(input("Enter value for c: "))
    result = (a + b) * c / 2 - a % b
    print(f"Result: {result}")
    # Inline conditional
    print("Result is divisible by 3" if result %
          3 == 0 else "Result is not divisible by 3")

    # call it for ask to try again
    try_again(choice)


# funtion to calculate the area of the triangle
def calculate_area_triangle(choice):
    print("Compute the area of a triangle.")
    base = float(input("Please enter the base: "))
    height = float(input("Please enter the height: "))
    area = 0.5 * base * height
    print(f"Area: {area}")
    # Inline conditional
    print(f"{'Area is more than 50' if area > 50 else 'Area is more than or equal to 50'}")

    # call it for ask to try again
    try_again(choice)


# funtion to calculate the perimiter
def calculate_perimeter(choice):
    print("Compute the perimeter of a rectangle.")
    length = float(input("Please enter the length: "))
    width = float(input("Please enter the width: "))
    perimeter = 2 * (length + width)
    print(f"Perimeter: {perimeter}")
    # Inline conditional
    print(f"{'Perimeter is more than 100' if perimeter > 100 else 'Perimeter is less than or equal to 100'}")

    # call it for ask to try again
    try_again(choice)


# choice the project
def choice_project(choice):

    if choice == 1:
        calculate_perimeter(choice)
    elif choice == 2:
        calculate_area_triangle(choice)
    elif choice == 3:
        pemdas_expression(choice)
    elif choice == 4:
        calculate_speed(choice)
    elif choice == 5:
        shopping_discount(choice)
    elif choice == 6:
        grade_evaluate(choice)
    elif choice == 7:
        calculate_bmi(choice)
    elif choice == 8:
        electric_bill_estimator(choice)
    elif choice == 9:
        math_expression(choice)
    elif choice == 10:
        voting_eligibility_checker(choice)
    else:
        print("Thank you!")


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

    choice = int(input("Please select any number: "))

    choice_project(choice)


# call it for starting the program
start_program()
