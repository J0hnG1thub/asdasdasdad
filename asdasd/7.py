try:
    name = input("Введите имя: ")

    if len(name) < 3:
        raise ValueError("Имя должно содержать не менее 3 символов!")

    age = int(input("Введите возраст: "))

    if age < 14 or age > 100:
        raise ValueError("Возраст должен быть от 14 до 100 лет!")

    email = input("Введите электронную почту: ")

    if "@" not in email or "." not in email:
        raise ValueError("Неправильный формат электронной почты!")

    password = input("Введите пароль: ")

    if len(password) < 8:
        raise ValueError("Пароль должен содержать не менее 8 символов!")

    print("\nРегистрация прошла успешно!")
    print("Имя:", name)
    print("Возраст:", age)
    print("Email:", email)

except ValueError as e:
    print("Ошибка:", e)
