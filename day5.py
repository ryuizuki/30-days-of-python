# ex 1
empty_list = []
# ex 2
list = ['you', 'are', 'stupid', 'as', 'fuck']
# ex 3
print(len(list))
# lenght of the list : 5
#ex4
first = (list[0])
mid = (list[2])
last = (list[4])
print(first, mid, last)                 # very funni "you stupid fuck"
#ex5
mixed_data_types = ['Ellen', 15, 165, 'in a relationship', 'France']
#ex6
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oralce', 'Amazon']
#ex7
print(it_companies)
#ex8
print(len(it_companies))
#ex9
first_company = (it_companies[0])
middle_company = (it_companies[3])
last_company = (it_companies[6])
print(first_company, middle_company, last_company)
#ex10
it_companies[4] = 'Youtube'
print(it_companies)
#ex 11
it_companies.append('IT')
print(it_companies)
#ex12
print(len(it_companies))
it_companies.insert(4, 'IT')
print(it_companies)
#ex13
it_companies[0] = it_companies[0].upper()
print(it_companies)
#ex14
print('#;   '.join(it_companies))
#ex15
print('Youtube' in it_companies)
#ex16
it_companies.sort()
print(it_companies)
#ex17
it_companies.sort(reverse=True)
print(it_companies)
#ex18
print(it_companies[4:8])
#ex19
print(it_companies[0:5])
#ex 20
middle = len(it_companies) // 2
print(it_companies[middle])
#ex21
it_companies.pop(0)
print(it_companies)
#ex 22
it_companies.remove('IT')
print(it_companies)
# ex23
it_companies.pop(6)
print(it_companies)
#ex 24
it_companies.clear
#ex25
del it_companies
#ex26
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
print(front_end + back_end)
#ex27
back_end = ['HTML', 'CSS', 'JS', 'React', 'Redux', 'Node', 'Express', 'MongoDB']
back_end.insert(5, 'Python')
back_end.insert(6, 'SQL')
#lvl 2
#ex1
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()
print(ages)

# min age is 19 and max is 26
ages.append(19)
ages.append(26)
print(ages)

#Find the median age (one middle item or two middle items divided by two)
n = len(ages)
if n % 2 == 1:
    median = ages[n // 2]
else:
    median = (ages[n // 2 - 1] + ages[n // 2]) / 2

print(median)
# median = 24 (idk how to find it in python, i might be autistic)

#Find the average age (sum of all items divided by their number )
avrg = sum(ages) / len(ages)
print(avrg)
# average = 22.75

#Find the range of the ages (max minus min)
age_range = max(ages) - min(ages)
print(age_range)        # = 7
#Compare the value of (min - average) and (max - average), use abs() method
min_diff = abs(min(ages) - avrg)
max_diff = abs(max(ages) - avrg)
print(min_diff)
print(max_diff)

print(195 / 2) # = 97.5
#   'Latvia','Lebanon are the mid countries (g ptet mal fait cet exercice gnng...)
# flemme de faire le reste! :D
