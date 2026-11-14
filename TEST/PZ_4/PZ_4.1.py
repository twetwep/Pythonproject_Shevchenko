#Дано целое число N (> 0). Найти сумму N2 + (N + 1)2 + (N + 2)2 + ... + (2N)2

n = input("Введите целое число больше нуля: ")

while type(n) != int:
    try:
        n = int(n)
        if n <= 0:
            print("Число должно быть больше нуля!")
            n = input("Введите целое число больше нуля: ")
    except ValueError:
        print("Неправильно ввели! Число должно быть целым")
        n = input("Введите целое число больше нуля: ")

summa = 0
current = n
limit = 2 * n

while current <= limit:
    summa += current ** 2
    current += 1

print("Сумма равна:", summa)