# Дана строка, содержащая по крайней мере один символ пробела. Вывести подстроку,
# расположенную между первым и последним пробелом исходной строки. Если
# строка содержит только один пробел, то вывести пустую строку.

def main():
    text = input("Введите строку с пробелами: ")

    if " " not in text:
        print("Ошибка ввода: строка должна содержать хотя бы один пробел.")
        return

    print("Исходная строка:", repr(text))

    first_space = text.find(" ")
    last_space = text.rfind(" ")

    if first_space == last_space:
        result = ""
    else:
        result = text[first_space + 1:last_space]

    print("Результирующая строка:", repr(result))


if __name__ == "__main__":
    main()