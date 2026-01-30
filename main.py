from student import Student

def main():
    name = input("ป้อนชื่อนักเรียน: ")
    score = int(input("ป้อนคะแนน: "))

    student = Student(name, score)
    grade = student.calculate_grade()

    print(f"{student.name} ได้เกรด {grade}")

if __name__ == "__main__":
    main()
