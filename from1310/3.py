a = int(input("Введите первое число диапозона: "))
b = int(input("Введите второе число диапозона: "))
for i in range(a, b):
    if i % 3 == 0:
        print("Fizz")
    if i % 5 == 0:
        print("Buzz")
    if i % 3 == 0 and i % 5 == 0:
        print("Fizz Buzz")
    else: print(i)