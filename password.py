import random

numbers = "0123456789"
letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
symbols = "!@#$%^&*()_+-=~`"

allchar = numbers + letters + symbols

user = input("How many characters do you want in your password? ")
password = ""

for i in range(int(user)):
    password += random.choice(allchar)


if user <= "0":
    print("Please enter a valid number greater than 0.")


else:    print("Your password is: " + password)