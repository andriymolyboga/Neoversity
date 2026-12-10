students = ["Anna", "Mark", "Ihor"]

students.append("Oleh")
students.extend(["Maria", "Dmytro"])
students.insert(1, "Yulia")

print("Список:", students)
print("Перший:", students[0])
print("Останній:", students[-1])

students[0] = "Anastasiia"

students.remove("Mark")

deleted_student = students.pop(2)
print("Видалений:", deleted_student)

print("Кількість:", len(students))
print("Індекс Yulia:", students.index("Yulia"))
print("Кількість Maria:", students.count("Maria"))

print("Новий відсортований:", sorted(students))
print("Початковий порядок:", students)

students.sort()
print("Після sort:", students)

students.sort(reverse=True)
print("У зворотному порядку:", students)

students.reverse()
print("Після reverse:", students)

backup = students.copy()
print("Резервна копія:", backup)

students.clear()
print("Після clear:", students)