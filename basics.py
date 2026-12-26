import json

student={"name": "Anshu", "skills": ["Python","AI"]}

print(student["name"])

def greeting(name):
    return f"Hey {name} , good evening!"


print(greeting(student["name"]))

print("--------------")

def introduce(student: dict) -> str:
    return f"{student["name"]} knows {", ".join(student["skills"]) }"

print(introduce(student))

print(type(student))
text = json.dumps(student)
print("text=====>", text)
print(type(text))

print("--------------")

try:
    student['city']
except KeyError:
    print("City is missing!")