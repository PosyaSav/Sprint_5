from faker import Faker
from random import randint as rnd
class Utils:
    def generate_email():
        return Faker().email()
    
    def generate_name():
        return Faker().name()

    def generate_password(len_password):
        if int(len_password) > 0:
            return rnd(10 ** (int(len_password) - 1), 10 ** (int(len_password)) - 1)
