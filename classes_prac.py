class Myclass:
    def __init__(self, students, tables, chairs):
        self.students = students
        self.teacher = 1
        self.tables = tables
        self.chairs = chairs
first_class = Myclass(30, 15, 30)
second_class = Myclass(25, 25, 30)
print(f"First class has {first_class.students} students.")
print(f"Second class has {second_class.tables} tables.")
print(f"Second class has {second_class.chairs} chairs.")
print(f"First class has {first_class.teacher} teacher.")