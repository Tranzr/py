import random 
num = [random.randint(-10, 10) for i in range(10)]
print("Список: ",num)
sum_neg = sum(x for x in num if x < 0)
sum_even = sum(x for x in num if x % 2 == 0)
sum_odd = sum(x for x in num if x % 2 != 0)
minxmax = min(num) * max(num)
x3 = 1
for i in range(0, len(num), 3):
    x3 *= num[i]

pos_index = [i for i, x in enumerate(num) if x > 0]
sum_other = sum(x for x in num[pos_index[0]+1 : pos_index[-1]] if x > 0) if len(pos_index) >= 2 else 0
print("Сумма отрицательных чисел: ",sum_neg)    
print("Сумма четных чисел: ",sum_even)
print("Сумма нечетных чисел: ",sum_odd)
print("Произведение чисел с индексами кратными 3: ",x3)
print("Произведение между минимальным и максимальным числом: ",minxmax)
print("Сумма положительных чисел между первым и последним: ",sum_other)