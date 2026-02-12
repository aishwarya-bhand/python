import re
pattern = "^[a-zA-Z0-9._%+-]+@gmail\.com$"
text= "aishwaryabhand.devops@gmail.com"
if re.match(pattern,text):
    print(text,"is valid email address")
else:
    print(text,"is not valid email address")