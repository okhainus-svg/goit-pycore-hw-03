import random
import re
from datetime import datetime


# Завдання 1
def get_days_from_today(date_str):
    try:
        given_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        today = datetime.today().date()
    except (TypeError, ValueError):
        return None

    return (today - given_date).days


# Завдання 2
def get_ticket_numbers(min_num, max_num, quantity):
    if (min_num < 1 or max_num > 1000 or min_num > max_num) or (quantity < 1 or quantity > max_num - min_num + 1):
        return []

    numbers = random.sample(range(min_num, max_num + 1), quantity)

    return sorted(numbers)

lottery_numbers = get_ticket_numbers(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)

# Завдання 3
def normalize_phone(phone_number):
    phone = re.sub(r"\D", "", phone_number)

    if phone.startswith("380"):
        return "+" + phone
    elif phone.startswith("0"):
        return "+38" + phone
    else:
        return ""

raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)
