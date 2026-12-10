python_students = {"Anna", "Mark", "Ihor"}
sql_students = {"Mark", "Olena", "Ihor"}

both = python_students & sql_students
everyone = python_students | sql_students
only_python = python_students - sql_students
only_one_course = python_students ^ sql_students

print("Обидва курси:", both)
print("Усі студенти:", everyone)
print("Лише Python:", only_python)
print("Лише один курс:", only_one_course)

python_students.add("Maria")
python_students.discard("Unknown")

print("Оновлена множина:", python_students)

unique_numbers = set([1, 2, 2, 3, 3, 4])
print("Унікальні числа:", unique_numbers)

permissions = frozenset({"read", "write"})

roles = {
    permissions: "Editor",
    frozenset({"read"}): "Viewer"
}

print(roles[permissions])