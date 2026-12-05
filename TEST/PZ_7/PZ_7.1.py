# Дан символ C и строки S, S0. Перед каждым вхождением символа C в строку S
# вставить строку S0.

def main():
    s = input("Введите исходную строку S: ")

    while True:
        try:
            c = input("Введите один символ C: ")
            if len(c) != 1:
                print("Нужно ввести ровно один символ.")
                continue
            break
        except Exception:
            print("Ошибка при вводе символа C.")

    s0 = input("Введите строку для вставки S0: ")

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