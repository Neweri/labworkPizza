from PizzaMVC.pizza_model import PizzaModel


class PizzaController:
    def __init__(self):
        self.model = PizzaModel()
        self.additional_ingredients = []
        self.own_ingredients = []

    def get_all_pizzas(self):
        """
        Получить все пиццы
        """
        return self.model.get_all_pizzas()

    def get_pizza(self, name):
        """
        Получить пиццу по названию
        """
        return self.model.get_pizza(name)

    def get_pizza_price(self, name):
        """
        Получить цену пиццы
        """
        pizza = self.model.get_pizza(name)
        return pizza["price"] if pizza else None

    def get_pizza_weight(self, name):
        """
        Получить вес пиццы
        """
        pizza = self.model.get_pizza(name)
        return pizza["weight"] if pizza else None

    def get_pizza_ingredients(self, name):
        """
        Получить состав пиццы
        """
        pizza = self.model.get_pizza(name)
        return pizza["ingredients"] if pizza else None


    def update_ingredients(self, name, ingredients):
        """
        Изменить состав
        """
        return self.model.update_ingredients(name, ingredients)

    def update_price(self, name, price):
        """
        Изменить
        """
        return self.model.update_price(name, price)

    def update_weight(self, name, weight):
        """
        Изменить вес
        """
        return self.model.update_weight(name, weight)

    def add_pizza(self, name, price, weight, ingredients):
        """
        Добавить пиццу
        """
        return self.model.add_pizza(name, price, weight, ingredients)

    def remove_pizza(self, name):
        """
        Удалить пиццу
        """
        return self.model.remove_pizza(name)


    def input_ingredients(self, is_own=False):
        """
        Ввод ингредиентов
        """
        print("\nВведите ингредиенты (стоп - закончить):")
        ingredients = []
        while True:
            ing = input("> ").strip()
            if ing.lower() in ['стоп', 'stop', 'конец', 'нет']:
                break
            if ing:
                ingredients.append(ing)
                if is_own:
                    self.own_ingredients.append(ing)
                else:
                    self.additional_ingredients.append(ing)
            else:
                print("Ингредиент не может быть пустым!")
        return ingredients

    def create_order_from_menu(self, name):
        """
        Создать заказ из меню
        """
        pizza = self.model.get_pizza(name)
        if not pizza:
            return None, "Пицца не найдена"
        result = {
            "name": name,
            "price": pizza["price"],
            "weight": pizza["weight"],
            "ingredients": pizza["ingredients"].copy(),
            "additional": self.additional_ingredients.copy()
        }
        if self.additional_ingredients:
            result["ingredients"].extend(self.additional_ingredients)
        self.model.save_order(result, name)
        self.additional_ingredients.clear()
        return result, "Заказ сохранен"

    def create_own_order(self, name):
        """
        Создать заказ своей пиццы
        """
        if not self.own_ingredients:
            return None, "Нет ингредиентов"

        result = {
            "name": name,
            "price": 200,
            "weight": 400,
            "ingredients": self.own_ingredients.copy(),
            "is_own": True
        }

        self.model.save_order(result, f"own_{name}")
        self.own_ingredients.clear()
        return result, "Заказ сохранен"