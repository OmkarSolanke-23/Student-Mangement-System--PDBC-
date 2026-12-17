
from mysql import connector


def get_connection():
    conn = connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="student_db"
    )
    return conn


# 1. add student
def add_student():
    print("\nenter student details:")

    reg_no = int(input("enter reg: "))
    student_name = input("enter name: ")
    course_name = input("enter course: ")
    total_fees = float(input("enter total fees: "))
    paid_fees = float(input("enter paid fees: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "insert into students values(%s, %s, %s, %s, %s)",
        (reg_no, student_name, course_name, total_fees, paid_fees)
    )

    conn.commit()
    print("student added successfully!")

    cursor.close()
    conn.close()


# 2. update student
def update_student():
    reg_no = int(input("enter registration number: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "select reg_no from students where reg_no = %s",
        (reg_no,)
    )

    row = cursor.fetchone()

    if row is None:
        print("student not found!")
        cursor.close()
        conn.close()
        return

    print("\nwhat do you want to update?")
    print("1. name")
    print("2. course")
    print("3. total fees")
    print("4. paid fees")

    choice = input("enter your choice: ").strip()

    if choice == "1":
        new_value = input("enter new student name: ")
        query = "update students set student_name = %s where reg_no = %s"

    elif choice == "2":
        new_value = input("enter new course name: ")
        query = "update students set course_name = %s where reg_no = %s"

    elif choice == "3":
        new_value = float(input("enter new total fees: "))
        query = "update students set total_fees = %s where reg_no = %s"

    elif choice == "4":
        new_value = float(input("enter new paid fees: "))
        query = "update students set paid_fees = %s where reg_no = %s"

    else:
        print("invalid choice!")
        cursor.close()
        conn.close()
        return

    cursor.execute(query, (new_value, reg_no))
    conn.commit()

    print("student updated successfully!")

    cursor.close()
    conn.close()


# 3. delete student
def delete_student():
    reg_no = int(input("enter registration number: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "delete from students where reg_no = %s",
        (reg_no,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("student deleted successfully!")
    else:
        print("student not found!")

    cursor.close()
    conn.close()


# 4. view all students
def view_student():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("select * from students")
    students = cursor.fetchall()

    if students:
        print("\nstudent details:")
        for student in students:
            print(
                f"reg no: {student[0]}, "
                f"name: {student[1]}, "
                f"course: {student[2]}, "
                f"total fees: {student[3]}, "
                f"paid fees: {student[4]}"
            )
    else:
        print("no students found!")

    cursor.close()
    conn.close()


# 5. search student by registration number
def search_student_by_reg():
    reg_no = int(input("enter registration number: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "select * from students where reg_no = %s",
        (reg_no,)
    )

    row = cursor.fetchone()

    if row:
        print(
            f"reg no: {row[0]}, name: {row[1]}, "
            f"course: {row[2]}, total fees: {row[3]}, "
            f"paid fees: {row[4]}"
        )
    else:
        print("student not found!")

    cursor.close()
    conn.close()


# 6. view students by course
def view_students_by_course():
    course_name = input("enter course name: ")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "select * from students where course_name = %s",
        (course_name,)
    )

    students = cursor.fetchall()

    if students:
        for student in students:
            print(student)
    else:
        print("no students found in this course!")

    cursor.close()
    conn.close()


# 7. calculate total revenue
def calculate_total_revenue():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("select sum(paid_fees) from students")
    total_revenue = cursor.fetchone()[0]

    print(f"total revenue: {total_revenue or 0}")

    cursor.close()
    conn.close()


# 8. calculate total pending fees
def calculate_pending_fees():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "select sum(total_fees - paid_fees) from students"
    )

    pending_fees = cursor.fetchone()[0]

    print(f"total pending fees: {pending_fees or 0}")

    cursor.close()
    conn.close()


# 9. count total students
def count_total_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("select count(*) from students")
    total_students = cursor.fetchone()[0]

    print(f"total students: {total_students}")

    cursor.close()
    conn.close()


# 10. course-wise student count
def count_students_by_course():
    course_name = input("enter course name: ")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "select count(*) from students where course_name = %s",
        (course_name,)
    )

    total_students = cursor.fetchone()[0]

    print(f"total students in {course_name}: {total_students}")

    cursor.close()
    conn.close()


# 11. count students with completed fees
def count_completed_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "select count(*) from students where total_fees = paid_fees"
    )

    completed_students = cursor.fetchone()[0]

    print(f"total completed students: {completed_students}")

    cursor.close()
    conn.close()


# 12. count students with pending fees
def count_pending_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "select count(*) from students where total_fees > paid_fees"
    )

    pending_students = cursor.fetchone()[0]

    print(f"total pending students: {pending_students}")

    cursor.close()
    conn.close()


# 13. display pending fees status
def display_pending_fees_status():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        select reg_no, student_name,
        total_fees - paid_fees as pending_fees
        from students
        where total_fees > paid_fees
    """)

    pending_students = cursor.fetchall()

    print("\npending fees status:")

    if pending_students:
        for student in pending_students:
            print(
                f"reg no: {student[0]}, "
                f"name: {student[1]}, "
                f"pending fees: {student[2]}"
            )
    else:
        print("no pending fees!")

    cursor.close()
    conn.close()


# 14. display course-wise revenue
def display_course_revenue():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        select course_name, sum(paid_fees) as revenue
        from students
        group by course_name
    """)

    course_revenue = cursor.fetchall()

    print("\ncourse revenue:")

    for course in course_revenue:
        print(f"course: {course[0]}, revenue: {course[1]}")

    cursor.close()
    conn.close()


# 15. display students with highest pending fees
def display_top_fee_pending_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        select reg_no, student_name,
        total_fees - paid_fees as pending_fees
        from students
        where total_fees > paid_fees
        order by pending_fees desc
        limit 5
    """)

    top_pending_students = cursor.fetchall()

    print("\ntop fee pending students:")

    for student in top_pending_students:
        print(
            f"reg no: {student[0]}, "
            f"name: {student[1]}, "
            f"pending fees: {student[2]}"
        )

    cursor.close()
    conn.close()


# 16. display course-wise fee summary
def display_course_fee_summary():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        select
            course_name,
            sum(total_fees),
            sum(paid_fees),
            sum(total_fees - paid_fees)
        from students
        group by course_name
    """)

    course_fee_summary = cursor.fetchall()

    print("\ncourse fee summary:")

    for course in course_fee_summary:
        print(
            f"course: {course[0]}, "
            f"total fees: {course[1]}, "
            f"paid fees: {course[2]}, "
            f"pending fees: {course[3]}"
        )

    cursor.close()
    conn.close()


# main menu
while True:

    print("\n========== student management system ==========")
    print("1. add student")
    print("2. update student")
    print("3. delete student")
    print("4. view all students")
    print("5. search student by registration number")
    print("6. view students by course")
    print("7. calculate total revenue")
    print("8. calculate total pending fees")
    print("9. count total students")
    print("10. course-wise student count")
    print("11. count students with completed fees")
    print("12. count students with pending fees")
    print("13. display pending fees status")
    print("14. display course-wise revenue")
    print("15. display students with highest pending fees")
    print("16. display course-wise fee summary")
    print("0. exit")

    choice = input("\nenter your choice: ").strip()

    if choice == "1":
        add_student()

    elif choice == "2":
        update_student()

    elif choice == "3":
        delete_student()

    elif choice == "4":
        view_student()

    elif choice == "5":
        search_student_by_reg()

    elif choice == "6":
        view_students_by_course()

    elif choice == "7":
        calculate_total_revenue()

    elif choice == "8":
        calculate_pending_fees()

    elif choice == "9":
        count_total_students()

    elif choice == "10":
        count_students_by_course()

    elif choice == "11":
        count_completed_students()

    elif choice == "12":
        count_pending_students()

    elif choice == "13":
        display_pending_fees_status()

    elif choice == "14":
        display_course_revenue()

    elif choice == "15":
        display_top_fee_pending_students()

    elif choice == "16":
        display_course_fee_summary()

    elif choice == "0":
        print("thank you for using student management system!")
        break

    else:
        print("invalid choice! please try again.")
