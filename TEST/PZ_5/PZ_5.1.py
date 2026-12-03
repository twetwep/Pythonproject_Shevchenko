#Составить функцию решения задачи: из заданного числа вычли сумму его цифр. Из
#результата вновь вычли сумму его цифр и т. д. Через сколько таких действий
#получится нуль?

def digit_sum(n):
    total = 0
    num = abs(n)
    while num > 0:
        total += num % 10
        num //= 10
    return total

def steps_to_zero(n):
    steps = 0
    while n > 0:
        n -= digit_sum(n)
        steps += 1
    return steps

while True:
    try:
        start_num = int(input("Введите целое число:"))
        if start_num >= 0:
            break
        print("Введите неотрицательно целое число:")
    except ValueError:
        print("Неправильно ввели! Введите целое число:")

result = steps_to_zero(start_num)
print("Количество действий до нуля:", result)
