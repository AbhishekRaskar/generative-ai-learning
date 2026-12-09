"""Day 06 practice: dictionaries."""

# TODO 1: Create a dictionary named student with name, language, and level.
student = {
    "name" : "Abhi",
    "language" : "Python",
    "level" : "Beginner"
}
student2 = dict(
    name = "Banu",
    language = "Python",
    level = "Beginner"
)
# TODO 2: Print the student's name using the "name" key.
print(student2)
# print(student.get("name"))
print(student["name"])
print(student2["name"])
# TODO 3: Add a "city" key with the value "Pune".
student["city"] = "Pune"
# TODO 4: Print the updated dictionary.
print(student)

# TODO 5: Loop through the dictionary and print each key and value.
for key in student:
    print(key, ":", student[key])