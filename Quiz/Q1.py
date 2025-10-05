def read(filename):
    students = [];
    try:
        with open(filename, "r") as file:
            for line in file:
                try:
                    name, grade_str = line.strip().split(",");
                    name = name.strip();
                    grade_str = grade_str.strip();
                    grade = int(grade_str);
                    students.append((name, grade));
                except ValueError:
                    print(f"Error: Invalid grade '{grade_str}' for student {name}")
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    return students

def calculate_average(students):
    if not students:
        return 0
    total = sum(grade for _, grade in students)
    return total / len(students)

if __name__ == "__main__":
    filename = "Records.txt"
    students = read(filename)
    print("\inValid Student Records:")
    for name, grade in students:
        print(f"{name}: {grade}")
    average = calculate_average(students)
    print(f"\nAverage Grade: {average:.2f}")
