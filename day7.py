# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

# ex1 (lvl1)
print(len(it_companies))

# ex 2 
it_companies.add('Twitter')
print(it_companies)

# ex 3

it_companies.update(['Meta', 'Nvidia'])
print(it_companies)

# ex 4 

it_companies.remove('Meta')
print(it_companies)

# ex 5
# remove() will raise errors if the item is not found meanwhile discard() will not raise any errors.

# ex 1 (lvl2)

A.union(B)
print(A.union(B))

# ex 2

A.intersection(B)
print(A.intersection(B))

# ex 3

A.issubset(B)
print(A.issubset(B)) # True

# ex 4

A.isdisjoint(B)
print(A.isdisjoint(B)) # False

# ex 5

A.union(B)
print(A.union(B))

B.union(A)
print(B.union(A))

# ex 6

A.symmetric_difference(B)
print(A.symmetric_difference(B)) # {27, 28}

# ex 7

del A
del B

# ex 1 lvl 3

ages = set(age)
print(ages)
print(len(age))
print(len(ages))            # the list is bigger than the set.

# ex 2 
print('A') # A is a string. It is usually named with quotes. It's a data type.
lst = ['Y', 'O', 'U'] # lst is a list. It can contains multiple data types as strings, integer, etc. It it 'surrounded' by '[]'/ crochet?
tpl = ('F', 'U', 'C', 'K') # tpl is a tuple. It can contains multpile data types & cannot be changed, it is ummutable unlike a list. It is 'surrounded' by '()'/ parentheses
st = {'N', 'O'} # st is a set. It can contains unordered and un-indexed distincs elements. It is mutable. It is 'surrounded' by '{}'

# ex 3
sentence = 'I am a teacher and I love to inspire and teach people.'         # help :broken_heart:

words = sentence.split()
unique_words = set(words)

print(unique_words)
print(len(unique_words))
