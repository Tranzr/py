import math
count = 0
max = 0
min = math.inf
while True:
    x = int(input("Введите число: "))
    count += x
    print("Сумма чисел: ", count)
    if max < x:
        max = x
    if min > x:
        min = x
    print("Минимум: ", min)
    print("Максимум: ", max)
    if x == 7:
        print("Goodbye!")
        break