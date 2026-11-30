from ingredients import give_ingredients
from inventory import show_ingredients, show_potions
from alchemy import craft_potion
from shop import sell_potions


def start_game():
    try:
        ingredients_inventory = {}
        potions_inventory = {}

        gold = 0
        day = 1
        max_days = 10
        target_gold = 5000

        print("=" * 40)
        print("       АЛХІМІК: ШЛЯХ МАЙСТРА")
        print("=" * 40)

        print("Ти — молодий алхімік.")
        print("Твоя мета — заробити 5000 золотих за 10 днів.")

        while day <= max_days and gold < target_gold:

            print("\n" + "=" * 40)
            print(f"ДЕНЬ {day}/{max_days}")
            print(f"Твоє золото: {gold}")
            print("=" * 40)

            give_ingredients(ingredients_inventory)

            while True:
                print("\n--- ГОЛОВНЕ МЕНЮ ---")
                print("1. Переглянути інгредієнти")
                print("2. Переглянути зілля")
                print("3. Створити зілля")
                print("4. Переглянути рецепти")
                print("5. Завершити день")

                try:
                    choice = int(input("\nТвій вибір: "))

                    if choice == 1:
                        show_ingredients(ingredients_inventory)

                    elif choice == 2:
                        show_potions(potions_inventory)

                    elif choice == 3:
                        craft_potion(
                            ingredients_inventory,
                            potions_inventory
                        )

                    elif choice == 4:
                        from alchemy import show_recipes
                        show_recipes()

                    elif choice == 5:
                        break

                    else:
                        print("Неправильний номер!")

                except ValueError:
                    print("Введи число від 1 до 5!")

                except Exception as error:
                    print("Помилка меню:", error)

            gold = sell_potions(potions_inventory, gold)

            print("\nДень завершено!")
            print(f"Твоє золото: {gold}")

            day += 1

        print("\n" + "=" * 40)

        if gold >= target_gold:
            print("ВІТАЄМО! ТИ ПЕРЕМІГ!")
            print("Ти став Великим алхіміком!")
            print(f"Твій заробіток: {gold} золота")

        else:
            print("ГРА ЗАВЕРШЕНА. ТИ ПРОГРАВ!")
            print("Тобі не вдалося стати Великим алхіміком.")
            print(f"Твій заробіток: {gold} золота")

        print("=" * 40)

    except Exception as error:
        print("Критична помилка гри:", error)