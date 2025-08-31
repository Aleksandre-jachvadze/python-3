import os, textwrap

code = textwrap.dedent('''
    """
    Employee list manager.
    - Stores employees in a list.
    - Prints all employees with count.
    - Allows user to remove one employee by name with validation.
    - Optional: allows adding a new employee.
    """

    def print_employees(employees):
        print(f"There are {len(employees)} employees:")
        for emp in employees:
            print(emp)
        print()

    def main():
        employees = [
            "John Smith",
            "Jackie Jackson",
            "Chris Jones",
            "Amanda Cullen",
            "Jeremy Goodwin"
        ]

        # Print initial list
        print_employees(employees)

        # Ask for employee to remove
        name_to_remove = input("Enter an employee name to remove: ").strip()

        if name_to_remove in employees:
            employees.remove(name_to_remove)
            print_employees(employees)
        else:
            print(f"Error: '{name_to_remove}' not found in employee list.")

        # Bonus: ask if want to add
        choice = input("Do you want to add a new employee? (y/n): ").strip().lower()
        if choice == 'y':
            new_emp = input("Enter new employee name: ").strip()
            if new_emp:
                employees.append(new_emp)
                print_employees(employees)
            else:
                print("No name entered, nothing added.")

    if __name__ == "__main__":
        main()
''')

folder_path = "/mnt/data/employee"
file_path = os.path.join(folder_path, "employee.py")

os.makedirs(folder_path, exist_ok=True)
with open(file_path, "w", encoding="utf-8") as f:
    f.write(code)

file_path
