day = int(input("Введите день рождения: "))
month = int(input("Введите месяц рождения: "))
year = int(input("Введите год рождения: "))


def get_weekday(day, month, year):  # Функция определения дня недели
    import datetime

    weekdays = [
        "понедельник",
        "вторник",
        "среда",
        "четверг",
        "пятница",
        "суббота",
        "воскресенье",
    ]
    date = datetime.date(year, month, day)
    return weekdays[date.weekday()]


print(get_weekday(day, month, year))


def is_leap_year(year):  # Функция проверки високосного года
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)  # Проверяем правила года


if is_leap_year(year):  # Проверяем год на високосность
    print("Високосный год")
else:
    print("Не високосный год")


def get_age(day, month, year):  # Функция расчета возраста
    import datetime

    today = datetime.date.today()
    age = today.year - year  # Вычисляем разницу в годах

    if (today.month, today.day) < (month, day):  # Проверяем наступление дня рождения
        age -= 1  # Уменьшаем возраст на один год

    return age  # Возвращаем полный возраст


print("Возраст:", get_age(day, month, year))  # Выводим возраст пользователя


def print_birth_date(day, month, year):  # Вывод даты звездочками
    digits = {
        "0": ["***", "* *", "* *", "* *", "***"],
        "1": ["  *", "  *", "  *", "  *", "  *"],
        "2": ["***", "  *", "***", "*  ", "***"],
        "3": ["***", "  *", "***", "  *", "***"],
        "4": ["* *", "* *", "***", "  *", "  *"],
        "5": ["***", "*  ", "***", "  *", "***"],
        "6": ["***", "*  ", "***", "* *", "***"],
        "7": ["***", "  *", "  *", "  *", "  *"],
        "8": ["***", "* *", "***", "* *", "***"],
        "9": ["***", "* *", "***", "  *", "***"],
    }

    date_groups = [  # Группы цифр даты
        f"{day:02d}",  # Форматируем день как две цифры
        f"{month:02d}",  # Форматируем месяц как две цифры
        f"{year:04d}",  # Форматируем год как четыре цифры
    ]

    for row in range(5):  # Перебираем строки шаблонов
        line = ""  # Начинаем строку вывода
        for group_index, group in enumerate(date_groups):  # Перебираем группы даты
            for char in group:  # Перебираем цифры в группе
                line += digits[char][row] + " "  # Добавляем цифру
            if group_index < len(date_groups) - 1:  # Если группа не последняя
                line += "  "  # Добавляем разделитель
        print(line.rstrip())  # Выводим строку без пробелов справа


print_birth_date(day, month, year)  # Запускаем вывод даты звездочками
