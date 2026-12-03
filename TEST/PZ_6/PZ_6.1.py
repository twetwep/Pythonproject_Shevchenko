# Дан список A размера N. Найти максимальный элемент из его элементов с
# нечетными номерами: A1, A3, A5, ...

import random

def main():
    try:
        n = int(input("Введите N: "))
        if n <= 0:
            print("N должно быть больше 0.")
            return
    except ValueError:
        print("Введите целое число.")
        return

    arr = []
    for _ in range(n):
        arr.append(random.randint(-50, 50))
    print("Исходный список:", arr)

    odd_elems = arr[0::2]
    print("Максимальный среди элементов с нечётными номерами:", max(odd_elems))


if __name__ == "__main__":
    main()