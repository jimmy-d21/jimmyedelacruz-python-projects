# Function to ask if you want to try again
def try_again(choice):
    again = input("Do you want to try again? (yes/no): ").lower()
    if again == "yes":
        choice_project(choice)
    else:
        print("Thank you for using this program! Goodbye!")


# Voting eligibility checker
def voting_eligibility_checker(choice):
    print("--- Voting Eligibility Checker ---")
    birth_year = int(input("Enter birth year: "))
    age = 2025 - birth_year
    print(f"Your age: {age}")
    # Inline conditional
    print("You are eligible to vote." if age >=
          18 else "You are not eligible to vote yet.")

    try_again(choice)


# Math expression
def math_expression(choice):
    print("--- Math Expression ---")
    x = float(input("Enter value for x: "))
    y = float(input("Enter value for y: "))
    z = float(input("Enter value for z: "))
    expression = x ** 2 + y / 2 - z * 3
    print(f"Expression result: {expression}")
    # Inline conditional
    print("The result is negative." if expression <
          0 else "The result is positive or zero.")

    try_again(choice)


# Electricity bill estimator
def electric_bill_estimator(choice):
    print("--- Electricity Bill Estimator ---")
    kWh = float(input("Enter kWh used: "))
    rate = 11.25
    fixed_charge = 50
    bill = (kWh * rate) + fixed_charge
    print(f"Estimated bill: ₱{bill}")
    # Inline conditional
    print("Your bill is over ₱1,000." if bill >
          1000 else "Your bill is ₱1,000 or below.")

    try_again(choice)


# BMI calculator
def calculate_bmi(choice):
    print("--- BMI Calculator ---")
    weight = float(input("Please enter your weight (kg): "))
    height = float(input("Please enter your height (m): "))
    bmi = weight / (height ** 2)
    print(f"Your BMI: {bmi}")
    # Inline conditional
    print(
        f"{'Underweight' if bmi < 18.5 else 'Normal weight' if bmi < 25 else 'Overweight' if bmi < 30 else 'Obese'}"
    )

    try_again(choice)


# Basic grade evaluator
def grade_evaluate(choice):
    print("--- Grade Evaluator ---")
    first_subject = int(input("Enter the first grade: "))
    second_subject = int(input("Enter the second grade: "))
    third_subject = int(input("Enter the third grade: "))
    total_average = (first_subject + second_subject + third_subject) / 3
    print(f"Total Average: {total_average}")
    # Inline conditional
    print("Congratulations! You passed!" if total_average >=
          75 else "Sorry, you failed. Keep trying!")

    try_again(choice)


# Shopping discount calculator
def shopping_discount(choice):
    print("--- Shopping Discount ---")
    food = input("Enter the item you purchased: ")
    quantity = float(input("Enter quantity: "))
    price = float(input("Enter the price per item: "))
    discount = 0.85  # 15% discount
    total = (quantity * price) * discount
    print(
        f"Thank you for buying {food}! Your total after discount is ₱{total}.")
    # Inline conditional
    print("Your discounted total is below ₱500."
          if total < 500 else "Your discounted total is ₱500 or higher.")

    try_again(choice)


# Speed calculator
def calculate_speed(choice):
    print("--- Speed Calculator ---")
    distance = float(input("Enter the distance (km): "))
    time = float(input("Enter the time (hours): "))
    speed = distance / time
    print(f"Speed: {speed} km/h")
    # Inline conditional
    print("You are driving over the speed limit (60 km/h)."
          if speed > 60 else "You are within the safe speed limit.")

    try_again(choice)


# PEMDAS expression
def pemdas_expression(choice):
    print("--- PEMDAS Expression ---")
    a = int(input("Enter value for a: "))
    b = int(input("Enter value for b: "))
    c = int(input("Enter value for c: "))
    result = (a + b) * c / 2 - a % b
    print(f"Result: {result}")
    # Inline conditional
    print("The result is divisible by 3."
          if result % 3 == 0 else "The result is not divisible by 3.")

    try_again(choice)


# Area of a triangle
def calculate_area_triangle(choice):
    print("--- Area of a Triangle ---")
    base = float(input("Enter the base: "))
    height = float(input("Enter the height: "))
    area = 0.5 * base * height
    print(f"Area: {area}")
    # Inline conditional
    print("The area is greater than 50."
          if area > 50 else "The area is 50 or less.")

    try_again(choice)


# Perimeter of a rectangle
def calculate_perimeter(choice):
    print("--- Perimeter of a Rectangle ---")
    length = float(input("Enter the length: "))
    width = float(input("Enter the width: "))
    perimeter = 2 * (length + width)
    print(f"Perimeter: {perimeter}")
    # Inline conditional
    print("The perimeter is greater than 100."
          if perimeter > 100 else "The perimeter is 100 or less.")

    try_again(choice)


# Main project choice handler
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
        print("Thank you for using this program!")


# Program start
def start_program():
    print("=== Python Mini Projects ===")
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

    choice = int(input("Please select a number (0–10): "))
    choice_project(choice)


# Run the program
start_program()
