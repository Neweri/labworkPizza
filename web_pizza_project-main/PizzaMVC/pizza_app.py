from PizzaMVC.pizza_controller import PizzaController
from PizzaMVC.pizza_view import PizzaView, PizzaViewSimple, PizzaViewPrice


class PizzaApp:
    def __init__(self):
        self.controller = PizzaController()
        self.view_full = PizzaView()
        self.view_simple = PizzaViewSimple()
        self.view_price = PizzaViewPrice()

    def client_mode(self):
        """
        Клиентский режим
        """
        print()
        print("ДОБРО ПОЖАЛОВАТЬ В ПИЦЦЕРИЮ!")
        print()

        print("1. Показать полное меню")
        print("2. Показать состав и вес")
        print("3. Показать только цены")
        choice = input("Выберите отображение меню: ")
        menu = self.controller.get_all_pizzas()
        if choice == '1':
            self.view_full.show_full_menu(menu)
        elif choice == '2':
            self.view_simple.show_menu_ingredients_weight(menu)
        elif choice == '3':
            self.view_price.show_menu_prices(menu)
        else:
            self.view_full.show_full_menu(menu)
        name = input("\nВведите название пиццы: ")
        if name in menu:
            print("\nДобавить дополнительные ингредиенты?")
            if input("Да/Нет: ").lower() in ['да', 'yes', 'y']:
                self.controller.input_ingredients()
            result, message = self.controller.create_order_from_menu(name)
            if result:
                print("Выберите как отобразить заказ:")
                print("1. Полная информация")
                print("2. Состав и вес")
                print("3. Только цена")
                view_choice = input("Ваш выбор: ")
                if view_choice == '1':
                    self.view_full.show_full_info(result)
                elif view_choice == '2':
                    self.view_simple.show_ingredients_and_weight(result)
                elif view_choice == '3':
                    self.view_price.show_price(result)
                else:
                    self.view_full.show_full_info(result)
                print(f"{message}")
        else:
            print("Создаем свою пиццу!")
            self.controller.input_ingredients(True)
            result, message = self.controller.create_own_order(name)

            if result:
                print("Ваша пицца готова!")
                self.view_full.show_full_info(result)
                print(f"{message}")

    def admin_mode(self):
        """
        Административный режим
        """
        print()
        print("АДМИНИСТРИРОВАНИЕ")
        print()

        while True:
            print("\n1. Показать меню (полное)")
            print("2. Показать состав и вес")
            print("3. Показать цены")
            print("4. Добавить пиццу")
            print("5. Удалить пиццу")
            print("6. Изменить цену")
            print("7. Изменить вес")
            print("8. Изменить состав")
            print("9. Выход")
            choice = input("Выберите действие: ")
            if choice == '1':
                menu = self.controller.get_all_pizzas()
                self.view_full.show_full_menu(menu)

            elif choice == '2':
                menu = self.controller.get_all_pizzas()
                self.view_simple.show_menu_ingredients_weight(menu)

            elif choice == '3':
                menu = self.controller.get_all_pizzas()
                self.view_price.show_menu_prices(menu)

            elif choice == '4':
                name = input("Название: ")
                price = float(input("Цена: "))
                weight = float(input("Вес (г.): "))
                ingredients = [i.strip() for i in input("Ингредиенты (через запятую): ").split(',') if i.strip()]

                if self.controller.add_pizza(name, price, weight, ingredients):
                    print(f"Пицца '{name}' добавлена!")
                else:
                    print("Такая пицца уже существует!")

            elif choice == '5':
                name = input("Название для удаления: ")
                if self.controller.remove_pizza(name):
                    print(f"Пицца '{name}' удалена!")
                else:
                    print("Пицца не найдена!")

            elif choice == '6':
                name = input("Название: ")
                new_price = float(input("Новая цена: "))
                if self.controller.update_price(name, new_price):
                    print(f"Цена для '{name}' обновлена!")
                else:
                    print("Пицца не найдена!")

            elif choice == '7':
                name = input("Название: ")
                new_weight = float(input("Новый вес (г.): "))
                if self.controller.update_weight(name, new_weight):
                    print(f"Вес для '{name}' обновлен!")
                else:
                    print("Пицца не найдена!")

            elif choice == '8':
                name = input("Название: ")
                ingredients = [i.strip() for i in input("Новый состав (через запятую): ").split(',') if i.strip()]
                if self.controller.update_ingredients(name, ingredients):
                    print(f"Состав для '{name}' обновлен!")
                else:
                    print("Пицца не найдена!")

            elif choice == '9':
                print("Выход из админ-режима...")
                break

            else:
                print("Неверный выбор!")

    def run(self, choice=None):
        if choice == '1':
            self.admin_mode()
        else:
            self.client_mode()