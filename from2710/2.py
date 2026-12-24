import random 
num = [random.randint(-10, 10) for i in range(10)]
print("Список: ",num)
list_even = []
list_odd = []
list_neg = []
list_pos = []
for i in num:
    if i % 2 == 0:
        list_even.append(i)
    if i % 2 != 0:
        list_odd.append(i)
    if i < 0:
        list_neg.append(i)
    if i > 0:
        list_pos.append(i)
print("Список четных чисел: ",list_even)
print("Список нечетных чисел: ",list_odd)
print("Список отрицательных чисел: ",list_neg)
print("Список положительных чисел: ",list_pos)