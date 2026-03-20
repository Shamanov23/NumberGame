# print("Моя первая программа!")

# x = 10
# y = 5

# total = x + y
# print(f"Сумма: {total}")

# import requests

# # Отправляем запрос на главную страницу Google
# response = requests.get("https://www.google.com")

# # Печатаем статус ответа (200 = успех)
# print(f"Статус ответа: {response.status_code}")

# # Печатаем длину полученного HTML-кода
# print(f"Длина HTML-кода: {len(response.text)} символов")


# def calculate_sum(a, b):
#     return a + b

# import requests

# response = requests.get("https://www.google.com")
# print(f"Статус ответа: {response.status_code}")
# print(f"Длина HTML-кода: {len(response.text)} символов")

import random

def check_guess(secret, guess):
    """Сравнивает догадку с загаданным числом"""
    if guess < secret:
        return "Слишком мало"
    elif guess > secret:
        return "Слишком много"
    else:
        return "Угадал!"

# Основная игра
secret_number = random.randint(1, 100)
print("Я загадал число от 1 до 100. Угадай!")

while True:
    try:
        user_guess = int(input("Твой вариант: "))
        result = check_guess(secret_number, user_guess)
        print(result)
        if result == "Угадал!":
            break
    except ValueError:
        print("Введи число!")