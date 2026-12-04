class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old.")


class Student(Person):
    def study(self):
        print("I am studying Computer Engineering.")


student1 = Student("Farhan", 18)

student1.introduce()
student1.study()
