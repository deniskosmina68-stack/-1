def sell_potions(potions_inventory, gold):
    try:
        if not potions_inventory:
            print("Немає зіль для продажу.")
            return gold

        print("\n--- АЛХІМІЧНА КРАМНИЦЯ ---")
        print("Ти можеш продати всі готові зілля.")

        answer = input("Продати всі зілля? (так/ні): ").lower()

        if answer == "так":
            from alchemy import potions

            earned = 0

            for name, amount in potions_inventory.items():
                price = potions[name]["price"]
                total = price * amount

                earned += total

                print(f"{name} x{amount} — {total} золота")

            gold += earned
            potions_inventory.clear()

            print(f"\nЗароблено: {earned} золота!")

        elif answer != "ні":
            print("Невідома команда.")

        return gold

    except Exception as error:
        print("Помилка продажу:", error)
        return gold