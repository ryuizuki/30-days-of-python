# ex 1 <3
sentence = "You need"
sentence_two = "more years to learn to drive."
space = " "

age = int(input("Enter your age: "))
if age > 18:
     print("You are old enough to drive.")
else:
     print(sentence + space + str(18 - age) + space + sentence_two)


# ex 2
sentence = "You are "
sentence_two = "years older than me"
sentence_three = "years younger than me"
equal = "="
your_age = 30
my_age = int(input("Enter your age "))
if my_age > your_age:
     print(sentence + str(my_age - your_age) + space + sentence_two)
elif my_age < your_age:
     print(sentence + str(your_age - my_age) + space + sentence_three)
else:
     print("We have the same age.")

# ex 1 lvl 2 

score = float(input("Enter the score: "))
if score == 100:
     print("A")
elif score > 90 and score < 100:
     print("A")
elif score > 80 and score < 89:
     print("B")
elif score > 70 and score < 79:
     print("C")
elif score > 60 and score < 69:
     print ("D")
else:
     print("F")


# ex 2 lvl 2

month = input("Enter month: ")

if month == "September" or month == "October" or month == "November":
    print("The season is Autumn.")
elif month == "December" or month == "January" or month == "February":
    print("The season is Winter.")
elif month == "March" or month == "April" or month == "May":
    print("The season is Spring.")
elif month == "June" or month == "July" or month == "August":
    print("The season is Summer.")
else:
    print("Idk what's your season bro")

# cleaner
month = input("Enter month: ")

if month in ["September", "October", "November"]:
    print("The season is Autumn.")
elif month in ["December", "January", "February"]:
    print("The season is Winter.")
elif month in ["March", "April", "May"]:
    print("The season is Spring.")
elif month in ["June", "July", "August"]:
    print("The season is Summer.")
else:
    print("Idk what's your season bro")



# ex 3 


fruits = ['banana', 'orange', 'mango', 'lemon']

fruit = input("Enter a fruit: ")
if fruit in fruits:
     print('That fruit already exist in the list')
else:
     fruits.append(fruit) 
     print(fruits)


# ex 1 lvl 3 

 person={
    'first_name': 'Ryu',
    'last_name': 'Kizaki',
    'age': 7900,
    'country': 'Finland',
    'is_married': False,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }

if ['skills'] in person:
     print(person('skills'[2]))

# flemme de faire :3/ à continuer :(
