student = {"Harry":87, "Von": 69, "Kirk": 67}

student["Lebron"] = 100
print(student)

student["Harry"] = 82
print(student)

del student["Harry"]
print(student)

print("Kirk got: ", student["Kirk"])