#Daryl Karney
#CIS261
#VIBE Coding

1# Student Grade Management Program
# Records are stored as a list of dictionaries.

FILENAME = "student_grades.txt"


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    return "F"


def get_score(test_number):
    while True:
        try:
            score = float(input(f"Test {test_number} score (0-100): "))
            if 0 <= score <= 100:
                return score
            print("Enter a score between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def add_student(students):
    print("\nADD STUDENT (type ESC for the name to return)")
    while True:
        name = input("Student name: ").strip()
        if name.upper() == "ESC":
            return
        student_id = input("Student ID: ").strip()
        if not name or not student_id or "|" in name or "|" in student_id:
            print("Name and ID are required and cannot contain '|'.")
            continue
        test1 = get_score(1)
        test2 = get_score(2)
        test3 = get_score(3)
        average = (test1 + test2 + test3) / 3
        students.append({
            "name": name, "id": student_id,
            "test1": test1, "test2": test2, "test3": test3,
            "average": average, "grade": calculate_grade(average)
        })
        print(f"Saved {name}: Average {average:.2f}, Grade {calculate_grade(average)}")
        save_students(students)


def display_students(students):
    if not students:
        print("No student records found.")
        return
    print(f"\n{'Name':<22} {'ID':<12} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Average':>9} {'Grade':>6}")
    print("-" * 80)
    for student in students:
        print(f"{student['name']:<22} {student['id']:<12} "
              f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
              f"{student['test3']:>8.2f} {student['average']:>9.2f} "
              f"{student['grade']:>6}")


def class_statistics(students):
    if not students:
        print("No student records available for statistics.")
        return
    averages = [student["average"] for student in students]
    print("\nCLASS STATISTICS")
    print(f"Highest average: {max(averages):.2f}")
    print(f"Lowest average:  {min(averages):.2f}")
    print(f"Class average:   {sum(averages) / len(averages):.2f}")


def search_student(students):
    name = input("Enter student name to search: ").strip().lower()
    matches = [student for student in students if name in student["name"].lower()]
    if matches:
        display_students(matches)
    else:
        print("No matching student found.")


def save_students(students):
    try:
        with open(FILENAME, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
        print("Student records saved.")
    except OSError as error:
        print(f"Error saving student records: {error}")


def load_students():
    students = []
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                try:
                    name, student_id, t1, t2, t3, avg, grade = line.rstrip("\n").split("|")
                    students.append({
                        "name": name, "id": student_id,
                        "test1": float(t1), "test2": float(t2),
                        "test3": float(t3), "average": float(avg),
                        "grade": grade
                    })
                except ValueError:
                    print("Skipped an invalid record in the student file.")
        print(f"Loaded {len(students)} student record(s).")
    except FileNotFoundError:
        print("No saved student file found. Starting with an empty list.")
    except OSError as error:
        print(f"Error loading student records: {error}")
    return students


def display_menu():
    print("\n=== STUDENT GRADE MANAGEMENT ===")
    print("1. Add Students")
    print("2. Display All Students")
    print("3. Class Statistics")
    print("4. Search by Name")
    print("ESC. Save and Exit")


def main():
    students = load_students()
    while True:
        display_menu()
        choice = input("Choose an option: ").strip().upper()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            class_statistics(students)
        elif choice == "4":
            search_student(students)
        elif choice == "ESC":
            save_students(students)
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1-4 or ESC.")


if __name__ == "__main__":
    main()
