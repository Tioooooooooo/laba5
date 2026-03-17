n = int(input("Сколько слов: "))
result = ""

for i in range(n):
    word = input("Введите слово: ")
    result += word + " "

print("Результат:", result)

result = ""

while True:
    word = input("Введите слово: ")
    if word == "stop":
        break
    result += word + " "

print("Результат:", result)

word = input("Введите слово: ")

if "ф" in word:
    print("Ого! Это редкое слово!")
else:
    print("Эх, это не очень редкое слово...")

import random

errors = 0
correct = 0

while errors < 3:
    a = random.randint(1, 10)
    b = random.randint(1, 10)

    answer = int(input(f"{a} + {b} = "))

    if answer == a + b:
        print("Правильно!")
        correct += 1
    else:
        print("Ответ неверный")
        errors += 1

print("Игра окончена. Правильных ответов:", correct)
