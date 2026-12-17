def check_odd_or_even(number):
    if number % 2 == 0:
        print(f"{number} is even")
    else:
        print(f"{number} is odd")
check_odd_or_even(3)


def multiply_by_two_numbers(number1, number2):
    print(f"number is: {number1}")
    print(f"number is: {number2}")
    number = number1 * number2
    check_odd_or_even(number)

def multiply(first_number, second_number):
    result = result_two_number(first_number, second_number)
    print(result)
multiply(44, 77)