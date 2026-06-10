#Can contain characters: A-Z, a-z, 0-9, and special characters:
#%,/,\,!,@,$,?,-(Punctuation marks)

import random
import string

passwordLength = int(input("Enter the length of the required password:"))
characters = string.ascii_letters + string.digits + string.punctuation

password = ""
for i in range(passwordLength):
    password += random.choice(characters)

print("The generated password is: ", password)