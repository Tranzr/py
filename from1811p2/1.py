x = []
def func():
    while True:
        choice = int(input("Введите число списка: "))
        x.append(choice)
        da = int(input("Хотите продолжить добавлять числа? 1.Да 2.Нет: "))
        if da == 1:
            continue
        if da == 2:
            m = min(x)
            ind = x.index(m)
            print("Конечный список:",x)
            print("Индексы минимального числа:",ind)
        else:
            print("Вы ввели другое число")
        break
print(func())