# ex1
empty_tuple = tuple()
# ex2
brothers = ('Pad', 'Kuro')
sisters = ('Shiro', 'Hiro')
# ex3
siblings = brothers + sisters
# ex 4
print(len(siblings))        # i have 4 siblings
# ex 5
siblings_list = list(siblings)
siblings_list.append('DAD')
siblings_list.append('MOM')
family_members = tuple(siblings_list)
print(family_members)

#lvl2
# ex1
siblings = family_members[0:4]
parents = family_members[4:]
print(siblings)
print(parents)
# ex2
fruits = ('apple', 'orange', 'strawberry', 'cherry')
vegetables = ('salad', 'pickles')
animal_products = ('milk', 'eggs')
food_stuff_tp = fruits + vegetables + animal_products
print(food_stuff_tp)
# ex3
food_stuff_lt = list(food_stuff_tp)
# ex 4
print(len(food_stuff_tp))
n = len(food_stuff_tp)
middle_tp = food_stuff_tp[n//2 - 1 : n//2 + 1]
print(middle_tp)
# ex 5 

first_three = food_stuff_lt[:3]
print(first_three)

last_three = food_stuff_lt[-3:]
print(last_three)
# ex6
del food_stuff_tp
# ex 7 
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)
