# Дано множество A из N точек (N > 2, точки заданы своими координатами x, у). Найти
# наименьший периметр треугольника, вершины которого принадлежат различным
# точкам множества A, и сами эти точки (точки выводятся в том же порядке, в котором
# они перечислены при задании множества A).
# Расстояние R между точками с координатами (x1, y1) и (x2, у2) вычисляется по формуле:
# R = √(x2 – x1)2 + (у2 – y1)2.
# Для хранения данных о каждом наборе точек следует использовать по два списка: первый
# список для хранения абсцисс, второй — для хранения ординат

import random

def main():
    try:
        n = int(input("Введите количество точек N (> 2): "))
        if n <= 2:
            print("N должно быть больше 2.")
            return
    except ValueError:
        print("Введите целое число.")
        return

    xs = [round(random.uniform(-10, 10), 2) for _ in range(n)]
    ys = [round(random.uniform(-10, 10), 2) for _ in range(n)]

    print("Абсциссы A:", xs)
    print("Ординаты A:", ys)

    min_per = None
    best_pts = None

    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                ab = ((xs[i] - xs[j]) ** 2 + (ys[i] - ys[j]) ** 2) ** 0.5
                bc = ((xs[j] - xs[k]) ** 2 + (ys[j] - ys[k]) ** 2) ** 0.5
                ca = ((xs[k] - xs[i]) ** 2 + (ys[k] - ys[i]) ** 2) ** 0.5
                per = ab + bc + ca
                if min_per is None or per < min_per:
                    min_per = per
                    best_pts = ((xs[i], ys[i]), (xs[j], ys[j]), (xs[k], ys[k]))

    print("Наименьший периметр:", round(min_per, 4), "вершины:", best_pts)


if __name__ == "__main__":
    main()