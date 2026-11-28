products = {
    "Хлеб": {"цена": 200, "количество": 10},
    "Молоко": {"цена": 450, "количество": 5},
    "Сахар": {"цена": 350, "количество": 8}
}

while True:
    print("\n--- МАГАЗИН ---")
    print("1. Просмотр товаров")
    print("2. Добавить товар")
    print("3. Изменить количество")
    print("4. Продать товар")
    print("5. Выход")

    choice = input("Выберите действие: ")

    try:
        if choice == "1":
            for name, info in products.items():
                print(name, "- Цена:", info["цена"],
                      "Количество:", info["количество"])

        elif choice == "2":
            name = input("Название товара: ")

            if name in products:
                print("Такой товар уже существует!")
                continue

            price = float(input("Цена товара: "))

            if price <= 0:
                raise ValueError("Цена должна быть больше нуля!")

            count = int(input("Количество товара: "))

            if count < 0:
                raise ValueError("Количество не может быть отрицательным!")

            products[name] = {
                "цена": price,
                "количество": count
            }

            print("Товар добавлен!")

        elif choice == "3":
            name = input("Название товара: ")

            if name not in products:
                raise KeyError("Товар не найден!")

            count = int(input("Новое количество: "))

            if count < 0:
                raise ValueError("Количество не может быть отрицательным!")

            products[name]["количество"] = count

            print("Количество изменено!")

        elif choice == "4":
            name = input("Название товара: ")

            if name not in products:
                raise KeyError("Товар не найден!")

            count = int(input("Сколько продать? "))

            if count <= 0:
                raise ValueError("Количество должно быть больше нуля!")

            if count > products[name]["количество"]:
                raise Exception("Недостаточно товара на складе!")

            products[name]["количество"] -= count

            total = products[name]["цена"] * count

            print("Товар продан!")
            print("Сумма продажи:", total)

        elif choice == "5":
            print("Выход из программы.")
            break

        else:
            print("Неверный выбор!")

    except ValueError as e:
        print("Ошибка ввода:", e)

    except KeyError as e:
        print("Ошибка:", e)

    except Exception as e:
        print("Ошибка:", e)
