import random

qualities = [
    "Звичайний", "Магічний", "Стародавній", "Рідкісний",
    "Темний", "Світлий", "Містичний", "Лісовий",
    "Крижаний", "Вогняний", "Отруйний", "Зачарований",
    "Королівський", "Дикий", "Небесний", "Підземний",
    "Срібний", "Золотий", "Драконячий", "Ельфійський"
]

materials = [
    "Корінь", "Листок", "Гриб", "Квітка", "Кристал",
    "Пил", "Пелюстка", "Насіння", "Кора", "Мох"
]

ingredients = []

for quality in qualities:
    for material in materials:
        ingredients.append(quality + " " + material)


def give_ingredients(inventory):
    try:
        for i in range(5):
            ingredient = random.choice(ingredients)

            if ingredient in inventory:
                if inventory[ingredient] < 25:
                    inventory[ingredient] += 1
            elif len(inventory) < 25:
                inventory[ingredient] = 1

        print("Ти отримав 5 нових інгредієнтів!")

    except Exception as error:
        print("Помилка видачі інгредієнтів:", error)