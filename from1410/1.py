a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
count_even = 0
len_even = 0
count_odd = 0
len_odd = 0
count9 = 0
len9 = 0
for i in range(a, b):
    if i % 2 == 0:
        count_even += i
        len_even += 1
    if i % 2 == 1:
        count_odd += i
        len_odd += 1
    if i % 9 == 0:
        count9 += i
        len9 += 1
print("Сумма четных чисел: ", count_even, "| Среднее арифметическое: ", count_even/len_even)
print("Сумма нечетных чисел: ", count_odd, "| Среднее арифметическое: ", count_odd/len_odd)
print("Сумма чисел кратных 9: ", count9, "| Среднее арифметическое: ", count9/len9)
