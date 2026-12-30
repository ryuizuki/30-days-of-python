countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


#ex 1 :
# map() est une fonction qui prend des fonctions et des itérables (un itérable est un objet ou une structure de données dont on peut parcourir les éléments un par un, généralement à l'aide d'une boucle)comme paramètre. 
# filter() est une fonction qui return a boolean pour chaque item de l'itérable spécifié. (ça filtre les items qui satisfait le filtering critère)
# reduce() est une fonction dans le module 'functools" (il faut l'importer). Prend 2 paramètres: une fonction et un itérable. return une valeur UNIQUE
# donc map() est une fonction prenant pour paramètres des fonctions et des itérables, filter() retourne une boleean et reduce() prends 2 paramètres: fonction & itérable. provient des moducles functools et return une valeur unique: tous ne retournet pas la même chose.

# ex 2 
# les fermetures sont crées lorsque une fonction est définie à l'intérieur d'une autre
# un décorateur est un "patron de conception" en Python qui permet d'ajouter de nouvelles fonctionnalités à un item existant sans modifier sa structure. Usually called before avant la définition de la fonction qu'on veut décorrer
# une fonction d'odre supérieur intégrées inclut "map()", "filter()" et "reduce()"

# ex 3
def cube(x):
    return x ** 3
numbers_cubed = map(cube, numbers)
print(list(numbers_cubed))

# ex 4 
for i in countries:
    print(i)

# ex 5 
for i in names:
    print(i)

# ex 6
for i in numbers:
    print(i)

# exlvl2

# 1
def upper(i):
    return i.upper()
print(list(map(upper, countries)))

# ex 2
def square(x):
    return x ** 2

print(list(map(square, numbers)))

# ex 3 

print(list(map(upper, names)))

# ex 4 
def if_land(i):
    if "land" in i:
        return True
    return False

print(list(filter(if_land, countries)))



# ex 5
def lenght_of(i):
    if len(i) == 6:
        return True
    return False

print(list(filter(lenght_of, countries)))

#ex 6
def lenght_of(i):
    if len(i) > 6:
        return True
    return False

print(list(filter(lenght_of, countries)))

# ex 7
def if_start(i):
    if i.startswith("E"):
        return True
    return False

print(list(filter(if_start, countries)))


# ex 8
from functools import reduce


total = reduce(
    lambda total, n: total + n,          
    filter(
        lambda n: n > 6,                 
        map(len, countries)            
    )
)

print(total)

# ex 9
def is_string(item):
    return isinstance(item, str)


def get_string_list(item):
    return list(filter(is_string, item))

print(get_string_list(countries))
print(get_string_list(["Yo", 3.5, "hi"])) # don't forget the [] for the list 

#ex 10
def sum_numbers(total, num):
    return total + num
    

total = reduce(sum_numbers, numbers)
print(total)

# ex 11
def sentence_country(i, country):
    if country == countries[-1]:
        return f"{i}, and {country}"
    return f'{i}, {country}'


print(reduce(sentence_country, countries), "are north European countries")

# ex 12
from countries import countries
def categorise_countries(pattern):
    return list(filter(lambda country: pattern in country, countries))

print(categorise_countries("land"))

# ex 13
def add_letter(counts, letter):
    counts[letter] = counts.get(letter, 0) + 1
    return counts

def count_first_letters(countries):
    letters = map(lambda country: country[0], countries)
    return reduce(add_letter, letters, {})
print(count_first_letters(countries))


# ex 14
def get_first_ten_countries(country):
    return country

# ex15

def get_last_ten_countries(country):
    return
