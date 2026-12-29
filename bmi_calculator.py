"""OASIS INFOBYTE - Python Task 2: BMI Calculator (Beginner)"""
import math


def get_positive_number(prompt):
    """Ask until the user types a number greater than zero."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if math.isfinite(value) and value > 0:
            return value
        print("Value must be a number greater than 0.")


def calculate_bmi(weight, height):
    return weight / (height ** 2)


def get_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Normal"
    if bmi < 30:
        return "Overweight"
    return "Obese"


def main():
    print("=== BMI Calculator ===")
    while True:
        weight = get_positive_number("Enter weight in kg: ")
        height = get_positive_number("Enter height in metres (example 1.70): ")
        if height > 3:
            print("Height looks too large. Use metres, not centimetres.")
            continue
        bmi = calculate_bmi(weight, height)
        print(f"Your BMI: {bmi:.2f}")
        print(f"Category: {get_category(bmi)}")
        if input("Calculate again? (y/n): ").strip().lower() != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
