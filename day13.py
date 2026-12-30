# syntax
# [expression for i in iterable if condition]

# ex 1

numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
positive_numbers = [i for i in numbers if i > 0]
print(positive_numbers)

#ex2

list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [ number for row in list_of_lists for number in row]
print(flattened_list)

#ex 3

numbers = [(i, i ** 0, i**1, i**2, i**3, i**4, i**5) for i in range(11)]
print(numbers)       

# ex 4

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
flatten_countries = [[c.upper(), c[:3].upper(), city.upper()] for row in countries for c, city in row]
print(flatten_countries)

#ex 5
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
lst_countries = [{'country': c.upper(), 'city': city.upper()} for row in countries for c, city in row]
print(lst_countries)

#ex 6
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
list_names = [ first + ' ' + last  for row in names for first, last in row]
print(list_names)

# ex 7

slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)
yes = lambda x1, y1, a: y1 - a * x1
print(yes(7,4,9))
a = slope(1,5,9,6)
b = yes(1,5,a)
print(f"y = {a}x + {b}")
