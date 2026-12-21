days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
try:
    day_num = int(input("Введите номер дня недели (1–7): "))
    if day_num < 1 or day_num > 7:
        raise IndexError   
    print(days[day_num - 1])
except ValueError:
    print("Введите номер дня")
except IndexError:
    print("Нет такого дня")
finally:
    print("Проверка завершена")
