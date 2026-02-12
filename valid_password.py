import re

pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"
password = input("Enter password: ")

if re.match(pattern, password):
    print("Valid Password")
else:
    print("Invalid Password")
