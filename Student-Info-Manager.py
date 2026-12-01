import json
Name = input("Enter name: ")
age = int(input("Enter age: "))
department = input("Enter department: ")
University = input("Enter University: ")
programming_language = input("Enter programming_language: ")

student = {
    "Name" : Name,
    "age" : age,
    "department" : department,
    "university" : University,
    "programming_language" : programming_language,
    
}

with open("student.json", "w") as file:
	json.dump(student, file, indent = 4)
with open("student.json", "r") as file:
	info = json.load(file)
	
print(info)