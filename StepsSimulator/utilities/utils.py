import re  # Модуль для проверки строк по шаблону (регулярные выражения)


# ✉️ Проверка корректности email
def email_validator(email: str):
    # Шаблон для проверки формата email
    pattern = (
        r"^(?!\.)(?!.*\.\.)[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+"
        r"@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$"
    )

    # Возвращает True, если email подходит под шаблон, иначе False
    return re.match(pattern, email) is not None


# 🔒 Проверка сложности пароля
def password_validation(password: str):
    # Быстрая проверка — длина не меньше 8 символов и нет пробелов
    if len(password) < 8 or " " in password:
        return False

    # Флаги (признаки) для проверки разных типов символов
    has_upper = False      # Есть ли хотя бы одна заглавная буква
    has_lower = False      # Есть ли хотя бы одна строчная буква
    has_digit = False      # Есть ли хотя бы одна цифра
    hasnot_space = True    # Отсутствуют ли пробелы
    has_special = False    # Есть ли хотя бы один спецсимвол

    # Проходим по каждому символу в пароле
    for symbol in password:
        if symbol.isupper():
            has_upper = True
        if symbol.islower():
            has_lower = True
        if symbol.isdigit():
            has_digit = True
        if symbol == ' ':
            hasnot_space = False
        if symbol in "!@#$%^&*()-=+,.?\"/\\":
            has_special = True

    # Итоговая проверка всех условий
    if has_upper and has_lower and has_special and has_digit and hasnot_space and 8 <= len(password) <= 64:
        return True
    else:
        return False


def simple_string_validation(value: str): # Для проверки Логина, Имени, Фамилии
    return not (len(value) < 1 or len(value) > 64 or " " in value)