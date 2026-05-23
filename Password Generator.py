import random
 
print("Welcome to password generator!")
 
length = int(input("Enter the length of the password: "))
characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()-+"
password = "".join(random.choice(characters) for _ in range(length))
print("Generated Password:", password)
