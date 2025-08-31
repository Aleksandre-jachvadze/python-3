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
        # sort by Last Name
        sorted_people = sorted(PEOPLE, key=lambda p: p["Last Name"])

        # Prepare rows for table
        rows = []
        for p in sorted_people:
            name = f"{p['First Name']} {p['Last Name']}"
            rows.append([name, p['Position'], p['Separation Date']])

        headers = ["Name", "Position", "Separation Date"]
        print(tabulate(rows, headers, tablefmt="github"))

    if __name__ == "__main__":
        main()
''')

folder_path = "/mnt/data/sorting"
file_path = os.path.join(folder_path, "sorting.py")

os.makedirs(folder_path, exist_ok=True)
with open(file_path, "w", encoding="utf-8") as f:
    f.write(code)

file_path
