# ex 1
import random
import string

def random_user_id():
    characters = string.ascii_lowercase + string.digits
    user_id = ""
    for _ in range(6):
        user_id += random.choice(characters)
    return user_id
print(random_user_id()) 


#ex 2

def user_id_gen_by_user():
    characters = string.ascii_lowercase + string.digits
    count = int(input("Numbers of IDS?: "))
    length = int(input('Number of characters?: '))
    ids = []
    for _ in range(count):
        user_id = ""
        for _ in range(length):
            user_id += random.choice(characters)
        ids.append(user_id)
    return ids

print(user_id_gen_by_user())


#ex 3
import numbers
import colorsys

def rgb_color_gen():
    r, g, b = (random.randint(0, 255) for _ in range(3))
    return f"rgb({r},{g},{b})"

print(rgb_color_gen())
