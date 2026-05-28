from student_registration import register_student
from course_enrollment import enroll_courses
from student_records import add_student
from student_records import display_students
from student_records import students

from sorting_searching import bubble_sort, linear_search

from fee_calculation import calculate_fee

from file_handling import save_student
from file_handling import read_students

from directory_scanner import scan_directory

from performance_analysis import analyze

while True:

    print("\n===== SMART CAMPUS SYSTEM =====")

    print("1. Register Student")
    print("2. Course Enrollment")
    print("3. Display Students")
    print("4.Sorting and searching")
    print("5. Calculate Fee")
    print("6. Save Records")
    print("7. Read Records")
    print("8. Scan Directory")
    print("9. Performance Analysis")
    print("10. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        student = register_student()
        add_student(student)

    elif choice == "2":

        courses = enroll_courses()
        print(courses)

    elif choice == "3":

        display_students()

    elif choice == "4":

        ids = [105, 102, 110, 108, 101, 115]

        print("Original IDs:", ids)

        sorted_ids = bubble_sort(ids)

        print("Sorted IDs:", sorted_ids)

        target = int(input("Enter ID to search: "))

        index = linear_search(sorted_ids, target)

        if index != -1:
            print("ID found at index", index)

        else:
            print("ID not found")

    elif choice == "5":

        total = calculate_fee(50000, 30000, 10000)
        print("Total Fee:", total)

    elif choice == "6":

        for s in students:
            save_student(s)

        print("Records saved successfully")

    elif choice == "7":

        read_students()

    elif choice == "8":

        path = input("Enter folder path: ")
        scan_directory(path)

    elif choice == "9":

        analyze()

    elif choice == "10":

        print("Exiting...")
        break

    else:

        print("Invalid choice")