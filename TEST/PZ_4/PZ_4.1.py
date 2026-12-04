#Дано целое число N (> 0). Найти сумму N2 + (N + 1)2 + (N + 2)2 + ... + (2N)2

while True:
    try:
        n = int(input("Введите N > 0: "))
        if n > 0:
            break
        print("N должно быть больше 0: ")
    except ValueError:
        print("Неправильно ввели! Введите целое число: ")

a = 0
total_sum = 0
while a <= n:
    total_sum += (n + a) ** 2
    a += 1
print("Сумма квадратов: ", total_sum)
