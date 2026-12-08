x = int(input("Введите размер стороны квадрата: "))
print("⬛" * x)
for i in range(x-2):
    print("⬛" + "  " * (x-2)+ "⬛")
print("⬛" * x)