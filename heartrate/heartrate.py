"""
Karvonen Heart Rate calculator
Formula: TargetHeartRate = (((220 - age) - restingHR) * intensity) + restingHR
"""

def read_positive_int(prompt, min_value=1, max_value=None):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("გთხოვთ, შეიყვანოთ მთელი რიცხვი (მაგ.: 22).")
            continue
        if value < min_value:
            print(f"რიცხვი უნდა იყოს მინიმუმ {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"რიცხვი არ უნდა აღემატებოდეს {max_value}-ს.")
            continue
        return value

def main():
    age = read_positive_int("შეიყვანეთ ასაკი (წლებში): ", min_value=1, max_value=120)
    resting_hr = read_positive_int("შეიყვანეთ გულისცემა მოსვენებულ მდგომარეობაში (bpm): ", min_value=20, max_value=200)

    print(f"\nResting Pulse: {resting_hr} Age: {age}")
    print("Intensity    | Rate")
    print("-------------|--------")

    for intensity_percent in range(55, 100, 5):
        if intensity_percent > 95:
            break
        intensity = intensity_percent / 100.0
        target = (((220 - age) - resting_hr) * intensity) + resting_hr
        bpm = round(target)
        print(f"{intensity_percent:>3}%         | {bpm} bpm")

if __name__ == "__main__":
    main()
