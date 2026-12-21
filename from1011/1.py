try:
    x = int(input("Введите целое число: "))
    print(x,"->",x ** 2)
except ValueError:
    print("Введите целое число")