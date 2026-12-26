count = 0
for i in range(100, 10000):
    s = str(i)
    if len(set(s)) == len(s):
        count += 1
print("Кол-во чисел у которых все цифры разные: ",count)