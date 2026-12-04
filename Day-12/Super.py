class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, branch):
        super().__init__(name, age)
        self.branch = branch

    def study(self):
        print(f"I study {self.branch}.")


student1 = Student("Farhan", 18, "Computer Engineering")

student1.introduce()
student1.study()
