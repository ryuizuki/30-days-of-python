age = 19
print(age)
height = 1.65
print(height)
complex_number = 7j
print(complex_number)

base = float(input('Enter base: '))
print(base)
height = float(input('Enter height'))
print(height)
area_of_triangle = 0.5 * base * height 
print(area_of_triangle)


a = float(input("Enter side a"))
b = float(input("Enter side b "))
c = float(input("Enter side c"))
perimeter_of_triangle = a + b + c
print(perimeter_of_triangle)


lenght = float(input("Enter lenght"))
width = float(input("Enter width"))
area = lenght * width
print(area)

perimeter = 2 * (lenght  + width)
print(perimeter)

r = float(input("Enter radius"))
pi = 3.14
area = pi * r * r
print(area)
circum = 2 * pi * r
print(circum)

# skip 8, 9, 10 cuz it's late and i dont wanna do fucking maths i forgot

x = -3
y = x * x + 6 * x + 9
print(y)
# x = ? y = 0                   ex11
# y = x²+6x+9 -> (a+b)²= a²+2ab+b²
# y =(x+3)²
# x = -3


print(len('python'))
print(len('dragon'))
print(len('python') > len('dragon'))        # ex 12

print('on' in 'python' and 'on' in 'dragon') # ex 13 ig AA

print('jargon' in 'I hope this course is not full of jargon')

print(not('on' in 'python' and 'on' in 'dragon'))

print(float(str(len('python'))))

# ex 17 : by using '%' ex:
print(10 % 2 == 0)
# it will return True

print(7 / 3 == 2.7)

print(type('10') == type(10))

hours = float(input('Enter hours: '))
rate = float(input('Enter rate per hour: '))
pay = hours * rate
print(pay)

years = float(input('Enter number of years you have lived: '))
seconds = years * 31536000
print(seconds)


print(1 * 1, 1 * 1, 1 * 1, 1 * 1, 1 * 1)
print(2 * 1, 1 * 1, 2*1, 2 * 2, 2 * 4)
print(3 * 1, 1 * 1, 3 * 1, 3 * 3, 3 * 9)
print(4 * 1, 1 * 1 , 4 * 1, 4 * 4, 8 * 8)
print(5 * 1, 1 * 1, 5 * 1, 5 * 5, 5 * 25)
