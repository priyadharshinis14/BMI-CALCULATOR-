def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi

def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

# User Input
try:
    weight = float(input("Enter your weight (in kg): "))
    height = float(input("Enter your height (in meters): "))

    if weight <= 0 or height <= 0:
        print("Please enter valid positive values.")
    else:
        bmi = calculate_bmi(weight, height)
        category = classify_bmi(bmi)

        print(f"\nYour BMI is: {bmi:.2f}")
        print(f"Category: {category}")

except ValueError:
    print("Invalid input! Please enter numeric values.")
