"""Day 15 practice: file input and output."""

# TODO 1: Open notes.txt in write mode and write "Learn Python\n".
with open("notes.txt","w",encoding="utf-8") as file:
    file.write("Learn Python\n")
# TODO 2: Open notes.txt in append mode and append "Practice every day\n".
with open("notes.txt","a",encoding="utf-8") as file:
    file.write("Practice every day\n")
# TODO 3: Open notes.txt in read mode and store its content in content.
with open("notes.txt","r",encoding="utf-8") as file:
    content = file.read()
# TODO 4: Print content.
print(content)