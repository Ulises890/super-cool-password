
import random

characters = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

number_char = int(input("Please declare the length of your password:"))

password = ""

for i in range(number_char):
    abc = random.choice(characters)
    password += abc


print(password)
