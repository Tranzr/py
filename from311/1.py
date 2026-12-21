a = int(input("Введите первое число диапозона: "))
b = int(input("Введите второе число диапозона: "))
sum_even = 0
sum_odd = 0
sum9 = 0
sum = 0
count = 0
for i in range(a, b):
    if i % 2 == 0:
        sum_even += i
    if i % 2 != 0:
        sum_odd += i
    if i % 9 == 0:
        sum9 += i
    sum += i
    count += 1
print("Сумма четных: ",sum_even)
print("Сумма нечетных: ",sum_odd)
print("Сумма кратных 9: ",sum9)
print("Среднее арифметическое: ",sum/count)