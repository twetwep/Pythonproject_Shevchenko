# Дан список A размера N. Найти максимальный элемент из его элементов с
# нечетными номерами: A1, A3, A5, ...

import random


def main():
    while True:
        try:
            n = int(input("Введите размер списка N: "))
            if n <= 0:
                print("N должно быть больше 0.")
                continue
            break
        except ValueError:
            print("Ошибка ввода: введите целое число.")

    arr = []
    for _ in range(n):
        arr.append(random.randint(-50, 50))
    print("Исходный список:", arr)

    odd_elems = arr[0::2]
    max_val = odd_elems[0]
    for x in odd_elems[1:]:
        if x > max_val:
            max_val = x

    print("Максимальный элемент среди A1, A3, A5, ...:", max_val)


if __name__ == "__main__":
    main()
