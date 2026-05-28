def save_student(student):

    with open("student_records.txt", "a") as file:

        file.write(
            f"{student['name']},"
            f"{student['score']},"
            f"{student['grade']}\n"
        )


def read_students():

    with open("student_records.txt", "r") as file:

        for line in file:
            print(line.strip())