# ex 1 
numbers = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
for i in range(11):
    print(i)

numbers = 0
while numbers < 10:
    print(numbers)
    numbers = numbers + 1

# ex 2

numbers = (10 , 9, 8, 7, 6, 5, 4, 3, 2, 1, 0)
for i in range(10, -1, -1):
    print(i)


numbers = 10
while numbers > 0:
    print(numbers)
    numbers = numbers - 1


#ex 3 

number = 1
symbol = '#'
while number < 8:
    print(symbol)
    symbol = symbol + '#'
    number = number + 1


#ex 4
rows = 7
columns = 7

for row in range(rows):
    for column in range(columns):
        print('#', end=' ')
    print()


# ex 5
a = 0

while a < 11:
    print(f'{a} x {a} = {a * a}')
    a = a + 1

# ex 6

my_list = ['Python', 'Numpy', 'Pandas', 'Django', 'Flask']
for key in my_list:
    print(key)


# ex 7 

y = 0
while y < 101:
    print(y)
    y = y + 2

# ex 8 
x = 0 
while x < 101:
    if x % 2 == 0:
        x += 1
        continue
    print(x)
    x = x + 1


# ex 1 lvl 2

sentence = 'The sum of all numbers is '
p = '.'
for i in range(101):
    print(i)
print(sentence + str(i / 2 * (i + 1))+ p)

#ex 2 lvl 2 

sentence_one = 'The sum of all evens is '
sentence_two = 'And the sum of all odds is '
sum_evens = 0
sum_odds = 0
for i in range(101):
    if i % 2 == 0:
        sum_evens += i
    else:
        sum_odds += i
print(sentence_one + str(sum_evens) + p + sentence_two + str(sum_odds) + p)

#ex 1 lvl 3

