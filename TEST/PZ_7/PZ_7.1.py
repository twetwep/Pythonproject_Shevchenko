# Дан символ C и строки S, S0. Перед каждым вхождением символа C в строку S
# вставить строку S0.

def main():
    s = input("Введите исходную строку S: ")
    c = input("Введите символ C: ")
    s0 = input("Введите строку для вставки S0: ")

    if len(c) != 1:
        print("Ошибка ввода: C должен быть одним символом.")
        return

    print("Исходная строка:", s)

    result = ""
    for ch in s:
        if ch == c:
            result += s0 + ch
        else:
            result += ch

    print("Результирующая строка:", result)


if __name__ == "__main__":
    main()