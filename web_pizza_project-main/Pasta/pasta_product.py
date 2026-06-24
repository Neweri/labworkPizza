from abc import ABC, abstractmethod

"""
Сделал пасту полностью по аналогии с приложенной версией пиццы, изменил только часть кода с добавлением ингредиентов 
в двух местах, т.к. пропускало пустую строку в ингредиенты
"""

class PastaProduct(ABC):

    @abstractmethod
    def make_pasta(self, order):
        pass

    @abstractmethod
    def add_additional_ingredient(self):
        pass

    @abstractmethod
    def cook_pasta(self, order):
        pass


class MenuPasta(PastaProduct):
    menu = {
        "Карбонара": [150, 250, ["спагетти", "бекон", "яичный желток", "сыр пармезан", "черный перец"]],
        "Болоньезе": [180, 280, ["спагетти", "фарш говяжий", "томатный соус", "морковь", "сельдерей", "сыр пармезан"]],
        "Песто": [170, 270, ["спагетти", "соус песто", "куриное филе", "вяленые томаты", "сыр пармезан"]]
    }
    additional_ingredients = []

    def make_pasta(self, order):
        if order in self.menu.keys() and self.additional_ingredients:
            return f"Готовим пасту {order} с составом:\n{', '.join(self.menu[order][2])}\nДополнительно: {', '.join(self.additional_ingredients)}"
        elif order in self.menu.keys():
            return f"Готовим пасту {order} со стандартным составом:\n{', '.join(self.menu[order][2])}\n"
        else:
            return f"Паста {order} не найдена в меню"

    def add_additional_ingredient(self):
        """
        изменил здесь немного код что бы не проходила пустая строка
        :return:
        """
        while True:
            ingredient = input("Выберите дополнительный ингредиент для пасты или нажмите стоп: ").strip()
            if ingredient.lower() in ['stop', 'end', 'стоп', 'конец', 'нет']:
                break
            if ingredient:
                self.additional_ingredients.append(ingredient)
            else:
                print("Ингредиент не может быть пустым. Попробуйте снова.")


    def cook_pasta(self, order):
        if order not in self.menu:
            return f"Паста {order} не найдена в меню"
        if not self.additional_ingredients:
            return f"Варим пасту {order} со стандартным составом:\n{', '.join(self.menu[order][2])}\n"
        else:
            return f"Варим пасту {order} с дополнительными ингредиентами:\n{', '.join(self.additional_ingredients)}\n"


class OwnPasta(PastaProduct):
    ingredients = []

    def make_pasta(self, order):
        """
        изменил здесь немного код что бы не проходила пустая строка
        :return:
        """
        print("\nСобираем свою пасту!")
        while True:
            ingredient = input("Выберите желаемый ингредиент для пасты или нажмите стоп: ")
            if ingredient.lower() in ['stop', 'end', 'стоп', 'конец', 'нет']:
                break
            if ingredient:
                self.ingredients.append(ingredient)
            else:
                print("Ингредиент не может быть пустым!")
        print()
        return f"Готовим пасту {order} с желаемыми ингредиентами:\n{', '.join(self.ingredients)}"

    def add_additional_ingredient(self):
        pass

    def cook_pasta(self, order):
        own_pasta = {order: [150, 200, self.ingredients]}
        return f"Варим пасту {order} с желаемыми ингредиентами:\n{', '.join(self.ingredients)}\n", own_pasta

    def save_own_pasta(self, order):
        """Сохранить свою пасту"""
        if not self.ingredients:
            return "Нет ингредиентов для сохранения!"
        own_pasta = {order: [200, 350, self.ingredients]}
        import json
        import time
        with open(f"Pasta/orders/{round(time.time(), 2)}_{order}.json", "w", encoding='utf-8') as fp:
            json.dump(own_pasta, fp, ensure_ascii=False, indent=2)
        return "Своя паста сохранена в файл"