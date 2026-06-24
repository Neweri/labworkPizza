from Pizza.pizza_creator import PizzaCreator, CreateMenuPizza, CreateOwnPizza
from Pasta.pasta_creator import PastaCreator, CreateMenuPasta, CreateOwnPasta
from PizzaMVC.pizza_app import PizzaApp


def client_code_pizza(creator: PizzaCreator, order: str):
    creator.add_additional_ingredient()
    print(creator.make_pizza(order))
    print(creator.bake_pizza(order))
    print(creator.save_order_to_json(order))


def client_code_pasta(creator: PastaCreator, order: str):
    creator.add_additional_ingredient()
    print(creator.make_pasta(order))
    print(creator.cook_pasta(order))
    print(creator.save_order_to_json(order))


if __name__ == "__main__":
    print("Добро пожаловать в наше кафе!")
    print("1 - Заказать пиццу")
    print("2 - Заказать пасту")

    choice = input("Выберите категорию (1 или 2): ")

    if choice == "1":
        # pizza_menu = ["Гавайская", "Грибная", "Сырный цыпленок", "Пепперони", "Тунец - тысяча островов"]
        # print("\nДоступные пиццы:")
        # for i, pizza in enumerate(pizza_menu, 1):
        #     print(f"{i}. {pizza}")
        #
        # user_order = input("\nВведите ваш заказ: ")
        # if user_order in pizza_menu:
        #     client_code_pizza(CreateMenuPizza(), user_order)
        # else:
        #     client_code_pizza(CreateOwnPizza(), user_order)
        app = PizzaApp()
        app.run()

    elif choice == "2":
        pasta_menu = ["Карбонара", "Болоньезе", "Песто"]
        print("\nДоступные пасты:")
        for i, pasta in enumerate(pasta_menu, 1):
            print(f"{i}. {pasta}")
        while True:
            user_order = input("\nВведите ваш заказ: ")
            if user_order:
                if user_order in pasta_menu:
                    client_code_pasta(CreateMenuPasta(), user_order)
                else:
                    client_code_pasta(CreateOwnPasta(), user_order)
                break
            else:
                print('Вы не выбрали заказ')

    else:
        print("Неверный выбор!")