import random
import string
from datetime import datetime, timedelta



domains = [
    "gmail.com",
    "yandex.ru",
    "mail.ru",
]


def generate_random_credentials(): 
    random_name = ''.join(random.choices(string.ascii_lowercase, k=5))
    random_password = ''.join(random.choices(string.ascii_lowercase, k=10))
    random_email = f"{random_name}@{random.choice(domains)}"
    return random_name, random_password, random_email

