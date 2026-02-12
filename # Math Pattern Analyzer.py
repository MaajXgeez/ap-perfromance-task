# Math pattern analyzer 
# This program analyzes a set of numbers entered by the user

def analyze_numbers(numbers):
    total = 0
    even_count = 0
    odd_count = 0

    # Iteration through the list
    for num in numbers:
        total += num
        if num % 2 == 0:  # Selection
            even_count += 1
        else:
            odd_count += 1

    average = total / len(numbers)

    # Check if arithmetic sequence
    is_arithmetic = True
    difference = numbers[1] - numbers[0]

    for i in range(len(numbers) - 1):
        if numbers[i + 1] - numbers[i] != difference:
            is_arithmetic = False

    return average, even_count, odd_count, is_arithmetic


# -------- Main Program --------

# Input
# Input
user_input = input("Enter numbers separated by spaces: ")
number_list = []

# Store data in a list safely
for value in user_input.split():
    try:
        number_list.append(int(value))
    except ValueError:
        print(f"'{value}' is not a valid number and was skipped.")

# Make sure we have at least one number
if len(number_list) == 0:
    print("No valid numbers entered. Program exiting.")
    exit()


if arithmetic:
    print("The numbers form an arithmetic sequence.")
else:
    print("The numbers do NOT form an arithmetic sequence.")
