def show_ingredients(inventory):
    try:
        print("\n--- ІНВЕНТАР ІНГРЕДІЄНТІВ ---")

        if not inventory:
            print("Інвентар порожній.")
            return

        for name, amount in inventory.items():
            print(f"{name} — {amount}/25")

        print(f"Зайнято слотів: {len(inventory)}/25")

    except Exception as error:
        print("Помилка інвентаря:", error)


def show_potions(inventory):
    try:
        print("\n--- ІНВЕНТАР ЗІЛЬ ---")

        if not inventory:
            print("Зіль поки немає.")
            return

        for name, amount in inventory.items():
            print(f"{name} — {amount}/10")

        print(f"Зайнято слотів: {len(inventory)}/10")

    except Exception as error:
        print("Помилка інвентаря:", error)


def add_potion(inventory, name):
    try:
        if name in inventory:
            if inventory[name] < 10:
                inventory[name] += 1
                return True

        elif len(inventory) < 10:
            inventory[name] = 1
            return True

        print("Інвентар зіль заповнений!")
        return False

    except Exception as error:
        print("Помилка додавання зілля:", error)
        return False


def add_ingredient(inventory, name):
    try:
        if name in inventory:
            if inventory[name] < 25:
                inventory[name] += 1
                return True

        elif len(inventory) < 25:
            inventory[name] = 1
            return True

        return False

    except Exception as error:
        print("Помилка додавання інгредієнта:", error)
        return False