name = input("Enter your name: ")
note = input("Enter a note: ")

with open("student_notes.txt", "a") as file:
    file.write(f"{name}: {note}\n")

try:
    age = int(input("Enter your age: "))
    print(f"You are {age} years old.")

except ValueError:
    print("Age must be a number.")
    
