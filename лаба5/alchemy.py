from ingredients import ingredients
from inventory import add_potion

import random

potion_names = [
    "Зілля здоров'я",
    "Зілля сили",
    "Зілля швидкості",
    "Зілля мудрості",
    "Зілля невидимості",
    "Зілля вогню",
    "Зілля льоду",
    "Зілля отрути",
    "Зілля захисту",
    "Зілля енергії"
]

potions = {}

for name in potion_names:
    for i in range(1, 6):
        potion_name = name + " " + str(i)

        potions[potion_name] = {
            "ingredients": [
                ingredients[len(potions) * 2],
                ingredients[len(potions) * 2 + 1]
            ],
            "price": random.randint(50, 200)
        }


def show_recipes():
    try:
        print("\n--- КНИГА РЕЦЕПТІВ ---")

        for number, (name, data) in enumerate(potions.items(), 1):
            print(f"\n{number}. {name}")
            print("Потрібно:", data["ingredients"])
            print("Ціна:", data["price"], "золота")

    except Exception as error:
        print("Помилка рецептів:", error)


def craft_potion(ingredients_inventory, potions_inventory):
    try:
        show_recipes()

        choice = int(input("\nВведи номер рецепта (0 — назад): "))

        if choice == 0:
            return