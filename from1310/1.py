a = int(input("Введите первое число диапозона: "))
b = int(input("Введите второе число диапозона: "))
for i in range(a, b):
    if i % 7 == 0:
        print(i)