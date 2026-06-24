class PizzaView:
    """
    Показывает всё (полная информация)
    """

    @staticmethod
    def show_full_info(pizza_data):
        """
        Показать полную информацию о пицце
        """
        if not pizza_data:
            print("Пицца не найдена!")
            return
        print()
        print(f"{pizza_data.get('name', 'Пицца')}")
        print()
        print(f"Цена: {pizza_data.get('price', 0)} руб.")
        print(f"Вес: {pizza_data.get('weight', 0)} г.")
        print(f"Состав: {', '.join(pizza_data.get('ingredients', []))}")

        if pizza_data.get('additional'):
            print(f"Дополнительно: {', '.join(pizza_data['additional'])}")
        if pizza_data.get('is_own'):
            print("Своя пицца")
        print()

    @staticmethod
    def show_full_menu(menu):
        """
        Показать полное меню
        """
        print()
        print("ПОЛНОЕ МЕНЮ ПИЦЦ")
        print()
        for i, (name, data) in enumerate(menu.items(), 1):
            print(f"\n{i}. {name}")
            print(f"{data['price']} руб. | {data['weight']} г.")
            print(f"{', '.join(data['ingredients'])}")
        print()


class PizzaViewSimple:
    """
    Показывает состав и вес
    """

    @staticmethod
    def show_ingredients_and_weight(pizza_data):
        """
        Показать состав и вес
        """
        if not pizza_data:
            print("Пицца не найдена!")
            return
        print()
        print(f"{pizza_data.get('name', 'Пицца')}")
        print()
        print(f"Вес: {pizza_data.get('weight', 0)} г.")
        print(f"Состав:")
        for i, ing in enumerate(pizza_data.get('ingredients', []), 1):
            print(f"   {i}. {ing}")
        print()

    @staticmethod
    def show_menu_ingredients_weight(menu):
        """
        Показать меню с составом и весом
        """
        print()
        print("МЕНЮ (Состав и вес)")
        print()
        for name, data in menu.items():
            print(f"\n{name} ({data['weight']} г.):")
            print(f"  {', '.join(data['ingredients'])}")
        print()


class PizzaViewPrice:
    """
    Показывает только
    """
    @staticmethod
    def show_price(pizza_data):
        """Показать только цену"""
        if not pizza_data:
            print("Пицца не найдена!")
            return
        price = pizza_data.get('price', 0)
        name = pizza_data.get('name', 'Пицца')
        print()
        print(f"{name}")
        print(f"Цена: {price} руб.")
        print()

    @staticmethod
    def show_menu_prices(menu):
        """Показать меню с ценами"""
        print()
        print("ПРАЙС-ЛИСТ")
        print()
        for name, data in menu.items():
            print(f"{name:} - {data['price']} руб.")
        print()
