# ex 1
dog = {}

# ex 2
dog = {'name' : 'Pikachu', 'breed' : 'Pokémon', 'legs' : '2', 'age' : '10' }

# ex 3

student = {'first_name' : 'Kill', 'last_name' : 'Yourself', 'gender' : 'non-binary', 'age' : '19', 'marital_status' : 'single', 'skills' : ['kill la kill ahh', 'fighting'], 'country' : 'Spain', 'address' : 'Idk' }

# ex 4 
print(len(student))

# ex 5
                                # needed help on that shi, be bettter gng.
skills = student['skills']
print(skills)   
print(type(skills))

# ex 6
student['skills'] = 'kill la kill ahh', 'fighting' , 'astonishing people'
print(student['skills'])

# ex 7
print(student.keys())

# ex 8 
print(student.values())

# ex 9
print(student.items())

# ex 10
student.pop('skills')

# ex 11
del dog
