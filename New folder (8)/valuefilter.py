def get_numbers():
    while True:
        user_input = input("Enter a list of numbers, separated by spaces: ").strip()
        if not user_input:
            print("Please enter at least one number.")
            continue
        try:
            numbers = [int(n) for n in user_input.split()]
            return numbers
        except ValueError:
            print("Invalid input. Please enter only numbers separated by spaces.")

def filter_even(numbers):
    return [n for n in numbers if n % 2 == 0]

def main():
    numbers = get_numbers()
    even_numbers = filter_even(numbers)
    if even_numbers:
        print("The even numbers are", " ".join(str(n) for n in even_numbers) + ".")
    else:
        print("There are no even numbers in the list.")

if __name__ == "__main__":
    main()
