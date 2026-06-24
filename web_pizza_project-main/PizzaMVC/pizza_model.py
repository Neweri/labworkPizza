import json
import time


class PizzaModel:
    def __init__(self):
        self.menu = {
            "Гавайская": {
                "price": 150,
                "weight": 450,
                "ingredients": ["сырный соус", "ветчина", "филе цыпленка", "ананасы", "сыр моцарелла", "базилик"]
            },
            "Грибная": {
                "price": 120,
                "weight": 420,
                "ingredients": ["чесночный соус", "ветчина", "свежие шампиньоны", "сыр моцарелла", "базилик"]
            },
            "Сырный цыпленок": {
                "price": 155,
                "weight": 460,
                "ingredients": ["сырный соус", "филе цыпленка", "свежие томаты", "сыр моцарелла", "базилик"]
            },
            "Пепперони": {
                "price": 170,
                "weight": 440,
                "ingredients": ["пицца-соус", "пепперони", "сыр моцарелла", "базилик"]
            },
            "Тунец - тысяча островов": {
                "price": 300,
                "weight": 480,
                "ingredients": ["соус тысяча островов", "тунец", "маслины", "сыр моцарелла", "лимон", "базилик"]
            },
        }

    def get_pizza(self, name):
        """
        Получить пиццу по названию
        """
        return self.menu.get(name)

    def get_all_pizzas(self):
        """
        Получить все пиццы
        """
        return self.menu

    def update_ingredients(self, name, ingredients):
        """
        Изменить состав
        """
        if name in self.menu:
            self.menu[name]["ingredients"] = ingredients
            return True
        return False

    def update_price(self, name, price):
        """
        Изменить цену
        """
        if name in self.menu:
            self.menu[name]["price"] = price
            return True
        return False

    def update_weight(self, name, weight):
        """
        Изменить вес
        """
        if name in self.menu:
            self.menu[name]["weight"] = weight
            return True
        return False

    def add_pizza(self, name, price, weight, ingredients):
        """
        Добавить новую пиццу
        """
        if name not in self.menu:
            self.menu[name] = {
                "price": price,
                "weight": weight,
                "ingredients": ingredients
            }
            return True
        return False

    def remove_pizza(self, name):
        """
        Удалить пиццу
        """
        if name in self.menu:
            del self.menu[name]
            return True
        return False

    def save_order(self, order_data, name):
        """
        Сохранить заказ
        """
        with open(f"PizzaMVC/orders/{round(time.time(), 2)}_{name}.json", 'w', encoding='utf-8') as f:
            json.dump(order_data, f, ensure_ascii=False, indent=2)