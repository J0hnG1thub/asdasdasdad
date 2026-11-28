products = {
    "Хлеб": {"цена": 200, "количество": 10},
    "Молоко": {"цена": 450, "количество": 5},
    "Сахар": {"цена": 350, "количество": 8}
}

MAX_SUM = 10000

try:
    print("--- Список товаров ---")

    for name, info in products.items():
        print(name, "- Цена:", info["цена"],
              "тг, Остаток:", info["количество"])

    product = input("\nВыберите товар: ")

    if product not in products:
        raise KeyError("Такого товара нет!")

    quantity = int(input("Введите количество: "))

    if quantity <= 0:
        raise ValueError("Количество должно быть больше нуля!")

    if quantity > products[product]["количество"]:
        raise Exception("Недостаточно товара на складе!")

    total = products[product]["цена"] * quantity

    if total > MAX_SUM:
        raise OverflowError("Сумма заказа превышает 10000 тенге!")

    print("\n--- Заказ оформлен ---")
    print("Товар:", product)
    print("Количество:", quantity)
    print("Стоимость:", total, "тг")

    products[product]["количество"] -= quantity

except KeyError as e:
    print("Ошибка:", e)

except ValueError:
    print("Ошибка: введите правильное количество!")

except OverflowError as e:
    print("Ошибка:", e)

except Exception as e:
    print("Ошибка:", e)
