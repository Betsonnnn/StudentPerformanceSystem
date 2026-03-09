import math


class Student:
    def __init__(self, student_id, name, branch, marks):
        self.student_id = student_id
        self.name = name
        self.branch = branch
        self.marks = marks

    def calculate_total(self):
        return sum(self.marks)

    def calculate_average(self):
        return self.calculate_total() / len(self.marks)

    def calculate_grade(self):
        avg = self.calculate_average()

        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"


students = []


def add_student():
    student_id = input("Enter ID: ")
    name = input("Enter Name: ")
    branch = input("Enter Branch: ")

    marks = []
    subjects = ["Math", "Physics", "Programming",
                "Electronics", "Signal Processing"]

    for subject in subjects:
        mark = int(input(f"Enter marks for {subject}: "))
        marks.append(mark)

    student = Student(student_id, name, branch, marks)
    students.append(student)

    print("Student added successfully!")


students = []


def display_students():
    for s in students:
        print("ID:", s.student_id)
        print("Name:", s.name)
        print("Branch:", s.branch)
        print("Total:", s.calculate_total())
        print("Average:", s.calculate_average())
        print("Grade:", s.calculate_grade())
        print("-----------------------")


def search_student():
    sid = input("Enter student ID to search: ")

    for s in students:
        if s.student_id == sid:
            print("Student Found")
            print(s.name, s.branch, s.marks)
            return

    print("Student not found")


def find_topper():
    topper = max(students, key=lambda s: s.calculate_total())

    print("Class Topper:")
    print(topper.name, topper.calculate_total())


def save_data():
    file = open("students.txt", "w")

    for s in students:
        line = f"{s.student_id},{s.name},{s.branch}," + \
            ",".join(map(str, s.marks))
        file.write(line + "\n")

    file.close()
    print("Data saved successfully")


def load_data():
    file = open("students.txt", "r")

    for line in file:
        data = line.strip().split(",")

        student_id = data[0]
        name = data[1]
        branch = data[2]
        marks = list(map(int, data[3:]))

        students.append(Student(student_id, name, branch, marks))

    file.close()
    print("Data loaded successfully")


def subject_average():
    subjects = 5
    averages = []

    for i in range(subjects):
        total = sum(s.marks[i] for s in students)
        averages.append(total / len(students))

    print("Subject-wise averages:", averages)


def standard_deviation():
    all_marks = []

    for s in students:
        all_marks.extend(s.marks)

    mean = sum(all_marks) / len(all_marks)

    variance = sum((x - mean) ** 2 for x in all_marks) / len(all_marks)

    std = math.sqrt(variance)

    print("Standard Deviation:", std)


def grade_count():
    grades = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}

    for s in students:
        g = s.calculate_grade()
        grades[g] += 1

    print("Grade Distribution:", grades)


while True:
    print("\n--- Student Performance System ---")
    print("1 Add Student")
    print("2 Display Students")
    print("3 Search Student")
    print("4 Find Topper")
    print("5 Subject Average")
    print("6 Standard Deviation")
    print("7 Grade Count")
    print("8 Save Data")
    print("9 Load Data")
    print("0 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        find_topper()

    elif choice == "5":
        subject_average()

    elif choice == "6":
        standard_deviation()

    elif choice == "7":
        grade_count()

    elif choice == "8":
        save_data()

    elif choice == "9":
        load_data()

    elif choice == "0":
        break

    else:
        print("Invalid choice")
