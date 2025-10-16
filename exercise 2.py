class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_info(self):
        print(f"Name: {self.name}, Age: {self.age}")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def show_info(self):
        print(f"Teacher - Name: {self.name}, Age: {self.age}, Subject: {self.subject}")


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def show_info(self):
        print(f"Student - Name: {self.name}, Age: {self.age}, ID: {self.student_id}")


class School:
    def __init__(self, name):
        self.name = name
        self.members = []  

    def add_member(self, person):
        self.members.append(person)
        print(f"{person.name} has been added to {self.name}.")

    def show_all_members(self):
        print(f"\n--- Members of {self.name} ---")
        for person in self.members:
            person.show_info()



teacher1 = Teacher("Mr. John", 40, "Mathematics")
student1 = Student("Alice", 16, "S1001")
student2 = Student("Bob", 17, "S1002")

school = School("Green Valley High School")
school.add_member(teacher1)
school.add_member(student1)
school.add_member(student2)

school.show_all_members()