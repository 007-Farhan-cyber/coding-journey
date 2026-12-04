class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
            print(f"My name is {self.name} and I am {self.age} years old.")

Student1 = Student("Farhan", 18)
Student2 = Student("Rugved", 18)

Student1.introduce()
Student2.introduce()
