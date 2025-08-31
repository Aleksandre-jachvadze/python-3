import os, textwrap

code = textwrap.dedent('''
    from tabulate import tabulate

    PEOPLE = [
        {
            "First Name":"Jake",
            "Last Name":"Jacobson",
            "Position":"Programmer",
            "Separation Date":""
        },
        {
            "First Name":"Tou",
            "Last Name":"Xiong",
            "Position":"Software Engineer",
            "Separation Date":"2016-10-05"
        },
        {
            "First Name":"John",
            "Last Name":"Johnson",
            "Position":"Manager",
            "Separation Date":"2016-12-31"
        },
        {
            "First Name":"Michaela",
            "Last Name":"Michaelson",
            "Position":"District Manager",
            "Separation Date":"2015-12-19"
        },
        {
            "First Name":"Sally",
            "Last Name":"Weber",
            "Position":"Web Developer",
            "Separation Date":"2015-12-18"
        },
        {
            "First Name":"Jacquelyn",
            "Last Name":"Jackson",
            "Position":"DBA",
            "Separation Date":""
        },  
    ]

    def main():
        search = input("Enter a search string: ").strip()

        # filter by first name containing search (case-insensitive)
        results = [p for p in PEOPLE if search.lower() in p["First Name"].lower() or search.lower() in p["Last Name"].lower()]

        if results:
            print("Results:")
            rows = []
            for p in results:
                name = f"{p['First Name']} {p['Last Name']}"
                rows.append([name, p['Position'], p['Separation Date']])
            headers = ["Name", "Position", "Separation Date"]
            print(tabulate(rows, headers, tablefmt="github"))
        else:
            print(f"No employee found with search: {search}")

    if __name__ == "__main__":
        main()
''')

folder_path = "/mnt/data/filtering"
file_path = os.path.join(folder_path, "filtering.py")

os.makedirs(folder_path, exist_ok=True)
with open(file_path, "w", encoding="utf-8") as f:
    f.write(code)

file_path
