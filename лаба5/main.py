from game import start_game


def main():
    try:
        start_game()

    except KeyboardInterrupt:
        print("\nГру перервано.")

    except Exception as error:
        print("Помилка запуску:", error)


if __name__ == "__main__":
    main()