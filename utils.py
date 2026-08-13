from faker import Faker
from random import randint as rnd
class Utils:

    

    def generate_email():
        return Faker().email()
    
    def generate_name():
        return Faker().name()

    def generate_password(len_password):
        password_set = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()_"
        password = ""
        if int(len_password) > 0:
            for i in range(int(len_password)):
                lit = rnd(0, len(password_set)-1)
                password += password_set[lit]
            return password
        return 0
