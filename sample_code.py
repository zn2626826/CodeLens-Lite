class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(self.name, self.age)


def calculate_marks(a, b, c, d, e, f):
    if a > 50:
        return a + b + c + d + e + f
    else:
        return 0


student = Student("Ali", 20)
student.display()

print(calculate_marks(60, 70, 80, 90, 50, 40))
