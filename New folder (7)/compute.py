def get_numbers():
    numbers = []
    while True:
        user_input = input("Enter a number: ").strip()
        if user_input.lower() == "done":
            break
        try:
            num = float(user_input)
            numbers.append(num)
        except ValueError:
            print("Invalid input. Please enter a number or 'done'.")
    return numbers

def compute_average(nums):
    if not nums:
        return 0
    total = 0
    for n in nums:
        total += n
    return total / len(nums)

def compute_min(nums):
    if not nums:
        return None
    minimum = nums[0]
    for n in nums[1:]:
        if n < minimum:
            minimum = n
    return minimum

def compute_max(nums):
    if not nums:
        return None
    maximum = nums[0]
    for n in nums[1:]:
        if n > maximum:
            maximum = n
    return maximum

def main():
    numbers = get_numbers()
    if not numbers:
        print("No numbers entered.")
        return

    print("Numbers:", ", ".join(str(int(n)) if n.is_integer() else str(n) for n in numbers))
    avg = compute_average(numbers)
    minimum = compute_min(numbers)
    maximum = compute_max(numbers)

    print(f"The average is {avg}.")
    print(f"The minimum is {minimum}.")
    print(f"The maximum is {maximum}.")

if __name__ == "__main__":
    main()
