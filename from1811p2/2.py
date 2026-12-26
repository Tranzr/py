def sort_numbers(numbers_str: str) -> str:
    numbers = [int(num) for num in numbers_str.split()]
    numbers.sort()
    return " ".join(map(str, numbers))
input_str = str(input("Введите числа через пробел: "))
result = sort_numbers(input_str)
print(result)  
