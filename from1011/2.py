try:
    a = int(input("Введите первое число: "))
    b = int(input("Введите второе число: "))
    print(a/b)
except ValueError:
    print("Нужно ввести два целых числа")
except ZeroDivisionError:
    print("На ноль делить нельзя")