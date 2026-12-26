count = 0
for i in range(100, 1000):
    s = str(i)
    if len(set(s)) < 3:
        count += 1
print("Кол-во чисел с 2 одинаковыми цифрами: ",count)