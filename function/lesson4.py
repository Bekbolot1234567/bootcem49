# 1
#
#
# try:
#     while True:
#         print('s')
# except KeyboardInterrupt:
#     print('призашло ошибка')
from os import mkdir
from tokenize import group
from unittest import result

# b = {
#     'дом', 'house',
#     'собака', 'dog',
#     'папка', 'folder',
#     'шапка', 'car',
#     'ноудбук', 'laptor',
#
# }
#
#
#
# word = input('Введите англиское слова:')
# try:
#     print(b[word])
# except KeyError:
#     print('ты куда лезешь брат нету такого,')
# 1

# student = {
#     'list_name': 'bekbol',
#     'first_name': 'kaske'
#
# }
#
# let = 18
# groups = {
#     'мугалим 1': 20,
#     'мугалим 2': 15,
#     'мугалим 3': 25,
#     'мугалим 4': 18,
#     'мугалим 5': 12,
# }
#
# for teacher, count in groups.items():
#     if count > let:
#         excluded = count - let
#         print(f"{teacher}: окуучулар {count}, исключено {excluded}, осталось {let}")
#     elif count < let:
#         free = let - count
#         print(f"{teacher}: окуучулар {count}, открыть набоор на {free} мест" )
#     else:
#         print(f"{teacher}: группа полная ({count}), все в порядке")



# 2
#
# for bulls in range(0,11):
#     for cows in range(0,21):
#         calves = 100 - bulls - cows
#         if calves < 0:
#             continue
#         if bulls * 10 + cows * 5 +  calves * 1 == 100:
#             print(bulls, cows, calves)
#             break
#     else:
#         continue
#     break
# else:
#     print(-1, -1, -1)

# 3



# s = float(input("s (км в первый день): "))
# a = float(input("a (нужный пробек): "))
#
# day = 1
# while a < s:
#     s *= 1.1
#     day += 1
#
# print(day)





5

s = float(input('введите цифру:'))
d = float(input('ввдете цифру: '))
op = input('введите символы +-*//: ')
if op == '+':
    result = s + d
elif op == '-':
    result = s - d
elif op == '*':
    result = s * d
elif op == '/':
    result = s / d
    if d == 0:
        result = 'ошипка: деление на ноль'
    else:
        result = s // d
elif op == '//':
    if d == 0:
        pass














# 7
#
# attempts = []  # список всех попыток
#
# while True:
#     value = input("Введите цифру: ").strip()
#     attempts.append(value)
#
#     if value == "1":
#         break
#
# print(f"Количество попыток: {len(attempts)}")
# print(f"Список попыток: {attempts}")



# 8
#
# fruits = ["яблоко", "банан", "груша"]
# fruits.append("апельсин")
# fruits[0] = "киви"
# print(fruits)



# 9
#
# 1. > ls
# 2. > ls -a
# 3. > cd 'папка'
# 4. > cd..
# 5. > mkdir
# 6. > rm -rf
# 7. > touch
# 8. > pwd
# 9. > clear
# 10. >
# 11. >
# 12. >




# 10

