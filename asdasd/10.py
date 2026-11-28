# Создание собственных исключений

class InvalidAgeError(Exception):
    pass

class InvalidEmailError(Exception):
    pass

class WeakPasswordError(Exception):
    pass


# Программа регистрации

try:
    name = input("Введите имя: ")
    age = int(input("Введите возраст: "))
    email = input("Введите email: ")
    password = input("Введите пароль: ")

    if age < 14 or age > 100:
        raise InvalidAgeError("Возраст должен быть от 14 до 100 лет!")

    if "@" not in email or "." not in email:
        raise InvalidEmailError("Неправильный формат электронной почты!")

    if len(password) < 8:
        raise WeakPasswordError("Пароль должен содержать минимум 8 символов!")

    print("\nРегистрация прошла успешно!")
    print("Имя:", name)
    print("Возраст:", age)
    print("Email:", email)

except ValueError:
    print("Ошибка: возраст должен быть целым числом!")

except InvalidAgeError as e:
    print("Ошибка возраста:", e)

except InvalidEmailError as e:
    print("Ошибка электронной почты:", e)

except WeakPasswordError as e:
    print("Ошибка пароля:", e)
