
import json
import os


# Собственные исключения
class BookNotFoundError(Exception):
    pass


class BookAlreadyIssuedError(Exception):
    pass


class BookNotIssuedError(Exception):
    pass


class DamagedFileError(Exception):
    pass


# Словарь библиотеки
library = {}


# Сохранение данных в файл
def save_data():
    try:
        with open("library.json", "w", encoding="utf-8") as file:
            json.dump(library, file, ensure_ascii=False, indent=4)

    except PermissionError:
        raise PermissionError("Нет доступа к файлу для записи!")

    finally:
        print("Операция сохранения завершена.")


# Загрузка данных из файла
def load_data():
    global library

    try:
        if not os.path.exists("library.json"):
            library = {}
            return

        with open("library.json", "r", encoding="utf-8") as file:
            library = json.load(file)

        if not isinstance(library, dict):
            raise DamagedFileError("Неправильная структура файла!")

        for book in library.values():
            if not isinstance(book, dict):
                raise DamagedFileError("Повреждены данные книги!")

            if "author" not in book or "issued" not in book:
                raise DamagedFileError("Отсутствуют данные книги!")

    except json.JSONDecodeError:
        raise DamagedFileError("Файл содержит повреждённые данные!")

    except PermissionError:
        raise PermissionError("Нет доступа к файлу!")

    else:
        print("Данные библиотеки успешно загружены.")

    finally:
        print("Загрузка данных завершена.")


# Добавление книги
def add_book():
    title = input("Введите название книги: ").strip()
    author = input("Введите автора: ").strip()

    if not title or not author:
        raise ValueError("Название и автор не могут быть пустыми!")

    if title in library:
        raise ValueError("Такая книга уже существует!")

    library[title] = {
        "author": author,
        "issued": False
    }

    print("Книга успешно добавлена!")
    save_data()


# Поиск книги
def search_book():
    title = input("Введите название книги: ").strip()

    if title not in library:
        raise BookNotFoundError("Книга не найдена!")

    book = library[title]

    print("Название:", title)
    print("Автор:", book["author"])
    print("Статус:",
          "Выдана" if book["issued"] else "В библиотеке")


# Выдача книги
def issue_book():
    title = input("Введите название книги: ").strip()

    if title not in library:
        raise BookNotFoundError("Книга не найдена!")

    if library[title]["issued"]:
        raise BookAlreadyIssuedError("Книга уже выдана!")

    library[title]["issued"] = True

    print("Книга выдана читателю!")
    save_data()


# Возврат книги
def return_book():
    title = input("Введите название книги: ").strip()

    if title not in library:
        raise BookNotFoundError("Книга не найдена!")

    if not library[title]["issued"]:
        raise BookNotIssuedError("Книга ещё не выдавалась!")

    library[title]["issued"] = False

    print("Книга успешно возвращена!")
    save_data()


# Главное меню
def main():
    while True:
        print("\n===== БИБЛИОТЕКА =====")
        print("1. Добавить книгу")
        print("2. Найти книгу")
        print("3. Выдать книгу")
        print("4. Вернуть книгу")
        print("5. Показать все книги")
        print("6. Выход")

        try:
            choice = int(input("Выберите действие: "))

            if choice == 1:
                add_book()

            elif choice == 2:
                search_book()

            elif choice == 3:
                issue_book()

            elif choice == 4:
                return_book()

            elif choice == 5:
                for title, book in library.items():
                    status = "Выдана" if book["issued"] else "В библиотеке"
                    print(title, "-", book["author"], "-", status)

            elif choice == 6:
                save_data()
                print("Выход из программы.")
                break

            else:
                raise ValueError("Выберите пункт от 1 до 6!")

        except ValueError as e:
            print("Ошибка ввода:", e)

        except BookNotFoundError as e:
            print("Ошибка:", e)

        except BookAlreadyIssuedError as e:
            print("Ошибка:", e)

        except BookNotIssuedError as e:
            print("Ошибка:", e)

        except DamagedFileError as e:
            print("Ошибка файла:", e)

        except PermissionError as e:
            print("Ошибка доступа:", e)

        except OSError as e:
            print("Ошибка работы с файлом:", e)


# Запуск программы
try:
    load_data()
except (DamagedFileError, PermissionError, OSError) as e:
    print("Не удалось загрузить библиотеку:", e)
    library = {}

main()
