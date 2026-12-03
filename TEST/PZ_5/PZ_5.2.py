#Описать функцию AddLeftDigit(D, K), добавляющую к целому положительному
#числу K слева цифру D (D — входной параметр целого типа, лежащий в диапазоне
#1-9, K — параметр целого типа, являющийся одновременно входным и выходным).
#С помощью этой функции последовательно добавить к данному числу K слева
#данные цифры D1 и D2, выводя результат каждого добавления

def add_left_digit(d,k):
    temp = k
    multi = 1
    while temp > 0:
        multi *= 10
        temp //= 10
    return d * multi + k

while True:
    try:
        k_num = int(input())
        d1 = int(input())
        d2 = int(input())
        if k_num > 0 and 1 <= d1 <= 9 and 1 <= d2 <= 9:
            break
        print("Ошибка K должно быть >0, а d1 и d2 от 1 до 9:")
    except ValueError:
        print("Неправильно ввели! Введите целые числа:")

k_num = add_left_digit(d1, k_num)
