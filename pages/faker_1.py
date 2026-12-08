# Назначение файла — изучение генерации тестовых данных с Faker
from faker import Faker

fake = Faker()  # Создание генератора тестовых данных

print(fake.first_name())
print(fake.last_name())
print(fake.email())
print(fake.address())
print(fake.phone_number())
print(fake.sentence())
print(fake.email())
print(fake.unique.email())  # Уникальный email в рамках генератора