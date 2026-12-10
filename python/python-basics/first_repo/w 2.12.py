names = ["Anna", "Mark", "Ihor"]
scores = [95, 88, 91]

print("RANGE:")
for number in range(2, 10, 2):
    print(number)

print("\nENUMERATE:")
for index, name in enumerate(names, start=1):
    print(index, name)

print("\nZIP:")
for name, score in zip(names, scores):
    print(f"{name}: {score}")

print("\nDICTIONARY:")
students = dict(zip(names, scores))

for key in students:
    print("Ключ:", key)

for value in students.values():
    print("Значення:", value)

for name, score in students.items():
    print(name, "=>", score)

print("\nПОШУК МАКСИМУМУ:")
best_student = max(students, key=students.get)

print(best_student, students[best_student])