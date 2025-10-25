# funtion to ask if you want to try again
def try_again(choice):
    again = input("Do you want to try again? (yes/no): ").lower()
    if again == "yes":
        choice_project(choice)
    else:
        print("thank you")


# funtion to calculate the area of the triangle
def calculate_area_triangle(choice):
    print("Compute the area of a triangle.")
    base = float(input("Please enter the base: "))
    height = float(input("Please enter the height: "))
    area = 0.5 * base * height
    print(f"Area: {area}")
    # inline conditional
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
    # inline conditional
    print(f"{'Perimeter is more than 100' if perimeter > 100 else 'Perimeter is less than or equal to 100'}")

    # call it for ask to try again
    try_again(choice)


# choice the project
def choice_project(choice):

    if choice == 1:
        calculate_perimeter(choice)
    elif choice == 2:
        calculate_area_triangle(choice)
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
