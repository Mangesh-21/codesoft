# Simple Unique Password Generator

import random

# Characters to use
letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$%^&*"

# Combine all characters
all_chars = letters + numbers + symbols

# User inputm
length = int(input("Enter password length: "))

# Generate password
password = ""
for i in range(length):
    password += random.choice(all_chars)

# Output
print("Your password is:", password)