import random
import string

def generate_plate():
    letters = ''.join(random.choices(string.ascii_uppercase, k=3))
    digits = ''.join(random.choices('0123456789', k=5))
    return letters + digits

# Ask the user how many plates to generate
count = int(input("How many license plates to generate? "))

for _ in range(count):
    print(generate_plate())