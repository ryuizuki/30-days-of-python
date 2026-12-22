from math import pi
# ex 1
def add_two_numbers(a,b):
    return a+b
print(add_two_numbers(1, 5))
# ex 2
def area_of_circle(r):
    input("Enter the radius of the circle : ")
    return pi * r  *r

# ex 3
def add_all_nums(*args):
    for item in args:
        if not isinstance(item, (int, float)):
            return f"Error: {item} is not a number."
    return sum(args)

print(add_all_nums(1, 2, 3)) 
print(add_all_nums(1, 2, '3'))

# ex 4

def convert_celsius_to_fahrenheit() :
    C = int(input("Enter Celcius :"))
    F = C * (9 / 5) + 32
    return(F)

print(convert_celsius_to_fahrenheit())

# ex 5

def check_season(month):
    if month in ["September","October", "November"]:
        season = "Autumn"
    elif month in ["December", "January", "February"]:
        season = "Winter"
    elif month in ["March", "April", "May"]:
        season = "Spring"
    elif month in ["June", "July", "September"]:
        season = "Summer"
    else: season = "Idk what's your season yo"
    return season 

print(check_season("June"))  

# ex 6
def calculate_slop(x1, x2, y1, y2):
    "Return the slope of the line passing through (x1, y1) and (x2, y2)."
    if x2 == x1:
        raise ValueError("Vertical line: the slope is undefined.")
    return (y2 - y1) / (x2 - x1)
print(calculate_slop(1, 2, 3, 6))
# js mm pas c quoi une linear slop, j'ai demandé de l'aide à claude, à refaire 


# ex 7

import math
# ax² + bx + c = 0
def solve_quadratic_eqn(a, b, c):
    "Return the set of real solutions of ax² + bx + c = 0."
    if a == 0:
        if b == 0:
            raise ValueError("a and b are both 0: not an equation in x")
        return {-c / b}

    discriminant = b**2 - 4*a*c

    if discriminant < 0:
        return set()

    root = math.sqrt(discriminant)
    return {(-b + root) / (2*a), (-b - root) / (2*a)}

print(solve_quadratic_eqn(1, -3, 2))
print(solve_quadratic_eqn(1, 0, 1)) 
# g fait de la merde

# ex 8
randomlist = ["Hi", "Fuck", "No", " ", "pen"]
def print_list(items):
    for i in items:
        print(i)

print_list(randomlist)

# ex 9
# lst.reverse()
def reverse_list(items):
    for i in items:
        list.reverse(items)
    print(items)

print(reverse_list([1, 2, 3, 4, 5]))
print(reverse_list(["A", "B", "C"]))

# ex 10

def capitalize_list_items(items):
    result = []
    for item in items:
        result.append(item.upper())
    return result

print(capitalize_list_items(["hi", "fuck", "no", " ", "pen"]))


# ex 11 

def add_item(list, items):
    list.append(items)
    return list
food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(add_item(food_stuff, 'Meat'))
numbers = [2, 3, 7, 9]
print(add_item(numbers, 5))  

# ex 12

def remove_item(list, items):
    list.remove(items)
    return list

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(remove_item(food_stuff, 'Mango'))
numbers = [2, 3, 7, 9]
print(remove_item(numbers, 3))

# ex 13

def sum_of_numbers(number):
    total = 0
    count = 1
    while count <= number:
        total += count
        count += 1
    return total
print(sum_of_numbers(5))
print(sum_of_numbers(10))
print(sum_of_numbers(100))




# ex 14
def sum_of_odds(number):
    total = 0
    for i in range(number+1):
        if i % 2 != 0:
            total+=i
    return total
print(sum_of_odds(100))

# ex 15

def sum_of_evens(number):
    total = 0
    for i in range(number):
        if i % 2 == 0:
            total+=i
    return total
print(sum_of_evens(100))

# ex 1 lvl 2

def evens_and_odds(number):
    evens = 0
    odds = 0
    for i in range(number + 1):
        if i % 2 ==0:
            evens += 1
        else:
            odds += 1
    print("The number of evens is", evens)
    print("The number of odds is", odds)

evens_and_odds(100)

#ex 2 lvl 2
import math 

print(math.factorial(5))

def factorial(n):
    total = 1
    for i in range(1, n + 1):
        total *= i
    return total
print(factorial(5))

# ex 3 lvl 2

def is_empty(value):
    return not value
print(is_empty)

#ex 4 lvl 2

def calculate_mean(list):
   total = sum(list) / len(list)
   return total
print(calculate_mean([2, 5, 6, 7]))

def calculate_median(numbers):
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    middle = n // 2

    if n % 2 == 1:
        return sorted_numbers[middle]
    return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2
print(calculate_median([5, 10, 18, 9]))


def calculate_mode():
    return None


def calculate_range():
    return None


def calculate_variance():
    return None

def calculate_std():
    return None


