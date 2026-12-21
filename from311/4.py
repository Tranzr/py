import math
sum = 0
min = math.inf
max = -math.inf
while True:
    x = int(input("Введите число: "))
    sum += x
    print("Сумма: ",sum)
    if min > x:
        min = x
    print("Минимум: ",min)
    if max < x:
        max = x
    print("Максимум: ",max)
    if x == 7:
        print("До свидания!")
        break