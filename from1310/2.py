a = int(input("Введите первое число диапозона: "))
b = int(input("Введите второе число диапозона: "))
count = 0
for i in range(a, b):
    print("Все числа диапозона: ", i)
for i in range(min(a, b), max(a, b)):
    print("Все числа в противоположном порядке: ", i)
for i in range(a, b):
    if i % 7 == 0:
        print("Числа кратные 7: ", i)
        if i % 5 == 0:
            count += 1
            print("Кол-во чисел кратных 5: ", i)