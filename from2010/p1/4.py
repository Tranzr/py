a = int(input("Введите длину прямоугольника: "))
b = int(input("Введите ширину прямоугольника: "))
for i in range(b):
    if i == 0 or i == b-1:
        print("⬛" * a)
    else:
        print("⬛" + "  " * (a-2) + "⬛")