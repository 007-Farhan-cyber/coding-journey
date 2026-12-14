import random
import string

length = int(input("Enter password length: "))

use_uppercase = input("Include uppercase letters? (y/n): ")
use_numbers = input("Include numbers? (y/n): ")
use_symbols = input("Include symbols? (y/n): ")

characters = string.ascii_lowercase

if use_uppercase == "y":
    characters += string.ascii_uppercase

if use_numbers == "y":
    characters += string.digits

if use_symbols == "y":
    characters += string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)

print("Generated password:", password)