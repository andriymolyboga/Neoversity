def analyze_point(point):
    match point:
        case (0, 0):
            return "Центр"

        case (x, 0):
            return f"На осі X: {x}"

        case (0, y):
            return f"На осі Y: {y}"

        case (x, y):
            return f"Точка ({x}, {y})"

        case _:
            return "Невідомі дані"


def analyze_pets(pets):
    match pets:
        case ["dog", "cat", _]:
            return "Собака, кіт та ще одна тварина"

        case ["dog", _, _]:
            return "Собака на першій позиції"

        case _:
            return "Інший набір тварин"


for point in [(0, 0), (5, 0), (0, 7), (2, 3)]:
    print(analyze_point(point))

print(analyze_pets(["dog", "fish", "cat"]))