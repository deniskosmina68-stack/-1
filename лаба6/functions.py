from decorator import convert_to_list

@convert_to_list
def get_text():
    return input("Введіть рядок: ")