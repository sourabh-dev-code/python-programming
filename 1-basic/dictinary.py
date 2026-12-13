student={"name":"sourabh", "age":28, "adrress":"Azamgarh"}
print(student)
print(student["age"])
print(student.get("name"))

student["age"]=50
print(student)

# print(student.pop("age"))
# print(student)
# print(student.popitem())
# print(student)

# del student["age"]
# print(student.keys())
# print(student.values())

# if "name" in student:
#     print("yes")
    
for key, value in student.items():
    print(key, value)
    
    print(student.items())