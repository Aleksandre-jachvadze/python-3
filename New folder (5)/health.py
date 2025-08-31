import os, textwrap

code = textwrap.dedent('''
    def main():
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        steps_data = {}
        goal = 10000

        # Input steps for each day
        for day in days:
            while True:
                try:
                    steps = int(input(f"Enter steps for {day}: "))
                    if steps < 0:
                        print("Steps cannot be negative. Try again.")
                        continue
                    steps_data[day] = steps
                    break
                except ValueError:
                    print("Please enter a valid number.")

        total_steps = sum(steps_data.values())
        avg_steps = total_steps / len(days)
        max_steps = max(steps_data.values())
        min_steps = min(steps_data.values())

        print(f"\\nTotal steps for the week: {total_steps}")
        print(f"Average steps per day: {avg_steps:.2f}")
        print(f"Maximum steps in a day: {max_steps}")
        print(f"Minimum steps in a day: {min_steps}")

        # Feedback for each day
        for day, steps in steps_data.items():
            if steps >= goal:
                print(f"Good job! You hit your goal on {day} with {steps} steps.")
            else:
                print(f"Try to walk more on {day}: only {steps} steps.")

    if __name__ == "__main__":
        main()
''')

folder_path = "/mnt/data/health"
file_path = os.path.join(folder_path, "health.py")

os.makedirs(folder_path, exist_ok=True)
with open(file_path, "w", encoding="utf-8") as f:
    f.write(code)

file_path
