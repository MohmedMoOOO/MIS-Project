from cassandra.cluster import Cluster


def main():
    cluster = Cluster(['127.0.0.1'])
    session = cluster.connect()

    print("=== Cassandra Task Started ===")
    print("Connected to Cassandra successfully.\n")

    print("1) Creating keyspace 'university' if it does not exist...")
    session.execute("""
    CREATE KEYSPACE IF NOT EXISTS university
    WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 1}
    """)
    print("Keyspace created or already exists.\n")

    print("2) Switching to keyspace 'university'...")
    session.set_keyspace("university")
    print("Now using keyspace: university\n")

    print("3) Dropping old materialized view and table if they exist...")
    session.execute("DROP MATERIALIZED VIEW IF EXISTS students_by_name")
    session.execute("DROP TABLE IF EXISTS students")
    print("Old objects removed successfully.\n")

    print("4) Creating table 'students' with composite primary key...")
    session.execute("""
    CREATE TABLE students (
        department_id int,
        student_id int,
        name text,
        age int,
        PRIMARY KEY (department_id, student_id)
    ) WITH CLUSTERING ORDER BY (student_id DESC)
    """)
    print("Table 'students' created successfully.\n")

    print("5) Inserting 5 rows...")

    session.execute("""
    INSERT INTO students (department_id, student_id, name, age)
    VALUES (1, 101, 'Ali', 20)
    """)
    print("Inserted row: (1, 101, 'Ali', 20)")

    session.execute("""
    INSERT INTO students (department_id, student_id, name, age)
    VALUES (1, 102, 'Sara', 21)
    """)
    print("Inserted row: (1, 102, 'Sara', 21)")

    session.execute("""
    INSERT INTO students (department_id, student_id, name, age)
    VALUES (1, 103, 'Omar', 22)
    """)
    print("Inserted row: (1, 103, 'Omar', 22)")

    session.execute("""
    INSERT INTO students (department_id, student_id, name, age)
    VALUES (2, 201, 'Mona', 23)
    """)
    print("Inserted row: (2, 201, 'Mona', 23)")

    session.execute("""
    INSERT INTO students (department_id, student_id, name, age)
    VALUES (2, 202, 'Khaled', 24)
    """)
    print("Inserted row: (2, 202, 'Khaled', 24)\n")

    print("6) Updating age of student with department_id=1 and student_id=101...")
    session.execute("""
    UPDATE students
    SET age = 25
    WHERE department_id = 1 AND student_id = 101
    """)
    print("Updated row successfully: Ali age changed to 25.\n")

    print("7) Deleting student with department_id=2 and student_id=202...")
    session.execute("""
    DELETE FROM students
    WHERE department_id = 2 AND student_id = 202
    """)
    print("Deleted row successfully: Khaled removed.\n")

    print("8) Selecting all remaining rows from table 'students'...")
    rows = session.execute("SELECT * FROM students")

    print("\n=== Final Data in students Table ===")
    row_count = 0
    for row in rows:
        row_count += 1
        print(
            f"Row {row_count}: "
            f"department_id={row.department_id}, "
            f"student_id={row.student_id}, "
            f"name={row.name}, "
            f"age={row.age}"
        )

    print(f"\nTotal remaining rows: {row_count}")

    print("\n9) Running test checks...")

    if row_count == 4:
        print("Test 1 Passed: 4 rows remain after deleting one row.")
    else:
        print("Test 1 Failed: Number of rows is not correct.")

    ali = session.execute("""
    SELECT * FROM students
    WHERE department_id = 1 AND student_id = 101
    """).one()

    if ali and ali.age == 25:
        print("Test 2 Passed: Ali's age was updated to 25.")
    else:
        print("Test 2 Failed: Ali's age was not updated correctly.")

    khaled = session.execute("""
    SELECT * FROM students
    WHERE department_id = 2 AND student_id = 202
    """).one()

    if khaled is None:
        print("Test 3 Passed: Khaled's row was deleted successfully.")
    else:
        print("Test 3 Failed: Khaled's row still exists.")

    cluster.shutdown()
    print("\nConnection closed.")
    print("=== Cassandra Task Finished ===")


if __name__ == "__main__":
    main()