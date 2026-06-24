from Pizza.Change_Pizza import ChangePizza
from Pasta.Change_Pasta import ChangePasta
from PizzaMVC.pizza_app import PizzaApp

# print()
# print("РАБОТА С ПИЦЦЕЙ")
# print()
#
# pizza_changer = ChangePizza('Грибная')
# print(pizza_changer.set_new_cost_price('Грибная', 200))
# print(pizza_changer.set_new_sale_price('Грибная', 300))
# print(pizza_changer.set_ingredients('Грибная', "чесночный соус", "колбаса", "шампиньоны", "сыр моцарелла", "базилик"))
# print(pizza_changer.add_to_menu('Грибная'))
# removed_data, new_menu = ChangePizza.remove_from_menu('Грибная')
# print(removed_data)
# print(new_menu)
# print(ChangePizza.remove_from_menu('Грибная'))

print()
print("РАБОТА С ПАСТОЙ")
print()

pasta_changer = ChangePasta('Карбонара')
print(pasta_changer.set_new_cost_price('Карбонара', 200))
print(pasta_changer.set_new_sale_price('Карбонара', 300))
print(pasta_changer.set_ingredients('Карбонара', "спагетти", "бекон", "яйцо", "сыр пармезан", "сливки"))
print(pasta_changer.add_to_menu('Карбонара'))
removed_data_pasta, new_menu_pasta = ChangePasta.remove_from_menu('Карбонара')
print(removed_data_pasta)
print(new_menu_pasta)
print(ChangePasta.remove_from_menu('Карбонара'))
app = PizzaApp()
app.run('1')
