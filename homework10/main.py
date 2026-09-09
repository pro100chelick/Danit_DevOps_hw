import random

def random_number():
    secret_number = random.randint(1, 100)
    max_attempts = 5

    print("Вгадайте число від 1 до 100")
    print(f"У вас є {max_attempts} спроб")

    for attempt in range (1, max_attempts + 1):
        user_number = int(input(f"Спроба {attempt}/{max_attempts}. Введіть ваше число: "))
        if user_number == secret_number:
            print("Вітаємо! Ви вгадали правильне число")
            return

        elif user_number > secret_number:
            print("Занадто високо")
        else:
            print("Занадто низько")

    print(f"Вибачте, у вас закінчилися спроби. Правильний номер був {secret_number}.")

random_number()