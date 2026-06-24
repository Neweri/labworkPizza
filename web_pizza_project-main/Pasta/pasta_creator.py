from abc import ABC, abstractmethod
from Pasta.pasta_product import MenuPasta, OwnPasta
import json
import time

"""
Сделал пасту полностью по аналогии с приложенной версией пиццы, изменил только часть кода с добавлением ингредиентов 
в двух местах, т.к. пропускало пустую строку в ингредиенты
"""

class PastaCreator(ABC):
    @abstractmethod
    def make_pasta(self, order):
        pass

    @abstractmethod
    def add_additional_ingredient(self):
        pass

    @abstractmethod
    def cook_pasta(self, order):
        pass

    @abstractmethod
    def save_order_to_json(self, order):
        pass


class CreateMenuPasta(PastaCreator):
    def __init__(self):
        self.pasta = MenuPasta()

    def make_pasta(self, order):
        return self.pasta.make_pasta(order)

    def add_additional_ingredient(self):
        return self.pasta.add_additional_ingredient()

    def cook_pasta(self, order):
        return self.pasta.cook_pasta(order)

    def save_order_to_json(self, order):
        menu_pasta = {order: MenuPasta.menu[order]}
        menu_pasta[order][2].extend(MenuPasta.additional_ingredients)
        if menu_pasta:
            with open(f"Pasta/orders/{round(time.time(), 2)}_{order}.json", 'w', encoding='utf-8') as fp:
                json.dump(menu_pasta, fp, ensure_ascii=False, indent=2)
        MenuPasta.additional_ingredients.clear()
        return "Заказ сохранен в файл orders.json"


class CreateOwnPasta(PastaCreator):
    def __init__(self):
        self.pasta = OwnPasta()

    def make_pasta(self, order):
        return self.pasta.make_pasta(order)

    def add_additional_ingredient(self):
        return self.pasta.add_additional_ingredient()

    def cook_pasta(self, order):
        return self.pasta.cook_pasta(order)[0]

    def save_order_to_json(self, order):
        return self.pasta.save_own_pasta(order)