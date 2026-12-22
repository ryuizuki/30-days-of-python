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