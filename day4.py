#ex 1 

space = ' '
first_word = 'Thirty'
second_word = 'Days'
third_word = 'Of'
fourth = 'Python'

print(first_word + space + second_word + space + third_word + space + fourth)

c = "Coding"
f = "For"
a = "All"
print(c + space + f + space + a)

company = c + space + f + space + a
print(company)

print(len(company))

print(company.upper())

print(company.lower())

print(company.capitalize())
print(company.title())
print(company.swapcase())

print(company[7:14])

print('Coding' in company)

print(company.replace('Coding', 'Python'))

sentence = 'Python For Everyone'
print(sentence.replace('Everyone', 'All'))

print(company.split(space))

idk = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(idk.split(space))

#ex 15 : The character at index 0 of the string "Coding For All" (company), is C
#ex 16: Its last index is 14, the last l of 'All'

print(company[10:])
#ex 17: The character at index 10 is the space.

print(len(sentence))
# contains 19 characters.
acronym_sentence = sentence[0] + sentence[7] + sentence[11]
print(acronym_sentence)

acronym_company = company[0] + company[7] + company [11]
print(acronym_company)

print(company.index("C"))
print(company.index("F"))
print(company.rfind("I"))

blob = 'You cannot end a sentence with because because because is a conjunction'
print(blob.index("because"))
print(blob.rindex("because"))
(print(blob.replace("because because because", space)))

print(blob.find("because"))
(print(blob.replace("because because because", space)))

print(company.startswith('Coding'))
# ex 27: yes (True)
print(company.endswith('Coding'))
# ex 28: no (False)

s = '   Coding For All      ' 
print(s.strip())

n = '30DaysOfPython'
o = 'thirty_days_of_python'
print(n.isidentifier())
print(o.isidentifier())
# thirty_days_of_python returns True

library = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(' # '.join(library))
# à revoir ngl j'ai galéré et pas voulu réfléchir

print('I am enjoying this challenge. \nI just wonder what is next')

print('Name \tAge \tCountry \tCity \nAsabeneh 250 \tFinland \tHelsinki')

radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of circle with a radius %d is %.2f.' %(radius, area)
print(formated_string)

radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of a circle with a radius {} is {:.2f}.'.format(radius, area) # 2 digits after decimal
print(formated_string)

a = 8
b = 6

print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a, b, a - b))
print('{} * {} = {}'.format(a , b, a * b))
print('{} / {} = {:.2f}'.format(a, b, a / b)) # :.2f = ça bloque les chiffres après la virgule
print('{} % {} = {}'.format(a, b, a % b))
print('{} // {} = {}'.format(a, b, a // b))
print('{} ** {} = {}'.format(a, b, a ** b))
