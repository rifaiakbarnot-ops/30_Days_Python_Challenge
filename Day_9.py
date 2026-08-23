

# Day 9
# Subject: Conditionals
# Started 01/07/2026
# Completed 02/07/2026

# By default, statements in Python script are executed sequentially from top to bottom. If the processing logic require so, the sequential flow of execution can be altered in two way:

# 1. Conditional execution: a block of one or more statements will be executed if a certain expression is true
# 2. Repetitive execution: a block of one or more statements will be repetitively executed as long as a certain expression is true. In this section, we will cover if, else, elif statements. The comparison and logical operators we learned in previous sections will be useful here.


# if
a = 3
if a > 0:
    print('A is a positive number')

# if else
a = 3
if a < 0:
    print('A is a negative number')
else:
    print('A is a positive number')

# if elif else
a = 0
if a > 0:
    print('A is a positive number')
elif a < 0:
    print('A is a negative number')
else:
    print('A is zero')

# Short hand

# syntax
# code if condition else code

print('A is a positive number') if a > 0 else print(
    'A is not a positive number')

# Nested loop

# syntax
# if condition:
#     code
#     if condition:
#     code

a = 0
if a > 0:
    if a % 2 == 0:
        print('A is a positive and even integer')
    else:
        print('A is a positive number')
elif a == 0:
    print('A is zero')
else:
    print('A is a negative number')

# Using and operator to avoid using nested loop

a = int(input('Enter your number: '))
if a >= 0 and a % 2 == 0:
    print('A is positive and even number')
elif a < 0 and a % 2 == 0:
    print('A is negative and even number')
elif a < 0 and a % 2 == 1:
    print('A is negative and odd number')
elif a > 0 and a % 2 == 1:
    print('A is positive and odd number')

# Exercises
print('---\n---\n---')

# 1. Get user input using input(“Enter your age: ”). If user is 18 or older, give feedback: You are old enough to drive. If below 18 give feedback to wait for the missing amount of years.

# Output:
# Enter your age: 30
# You are old enough to learn to drive.
# Output:
# Enter your age: 15
# You need 3 more years to learn to drive.

while True:  # While loop + try-except untuk memastikan input berupa integer.
    try:
        age = int(input('Enter your age: '))
        if age < 0:
            print('Age must not be negative!')
            continue  # Ketika user input negatif, langsung diminta memasukkan age lagi
        elif age == 0:
            print('Age must not be zero!')
            continue  # Ketika user input 0, langsung diminta memasukkan age lagi
        elif age >= 18:
            print('You are old enough to drive')
        else:
            missing = 18 - age
            print(f'You need {missing} more years to learn to drive.')
        break

    except ValueError:
        print('Age must be a number')


# 2. Compare the values of my_age and your_age using if … else. Who is older (me or you)? Use input(“Enter your age: ”) to get the age as input. You can use a nested condition to print 'year' for 1 year difference in age, 'years' for bigger differences, and a custom text if my_age = your_age.

# Output:
# Enter your age: 30
# You are 5 years older than me.

age = 20
your_age = age

while True:

    try:
        my_age = int(input('Enter my age: '))
        if my_age <= 0:
            print('My age should not be less or same than zero')
            continue

        difference = abs(my_age - your_age)

        if my_age > your_age and difference == 1:
            print('I am 1 year older than you')

        elif my_age < your_age and difference == 1:
            print('You are 1 year older than me')

        elif my_age == your_age:
            print('We have the same age')

        elif my_age > your_age:
            print(f'I am {difference} years older than you')

        else:
            print(f'You are {difference} years older than me')

        break

    except ValueError:
        print('My age should be a number')


# 3. Get two numbers from the user using input prompt. If a is greater than b return a is greater than b, if a is less b return a is smaller than b, else a is equal to b.

# # Output:
# Enter number one: 4
# Enter number two: 3
# 4 is greater than 3

while True:

    try:

        a = int(input('Enter number one: '))
        b = int(input('Enter number two: '))

        if a > b:
            print(f'{a} is greater than {b}')
        elif a < b:
            print(f'{a} is smaller than {b}')
        else:
            print(f'{a} is equal to {b}')
        break

    except ValueError:
        print('Input must be Integer')


# 4. Write a code which gives scores to students according to theirs scores:

# Grading
# 90-100, A
# 80-89, B
# 70-79, C
# 60-69, D
# 0-59, F

while True:

    try:

        scores = int(input('Enter your scores: '))

        if not 0 <= scores <= 100:
            print('Score must be between 0 and 100')
            continue

        if scores >= 90:
            print('Your grade is A')
        elif scores >= 80:
            print('Your grade is B')
        elif scores >= 70:
            print('Your grade is C')
        elif scores >= 60:
            print('Your grade is D')
        else:
            print('Your grade is F')
        break

    except ValueError:
        print('Scores must be an Integer')


# 5. Get the month from user input then check if the season is Autumn, Winter, Spring or Summer. If the user input is: September, October or November, the season is Autumn. December, January or February, the season is Winter. March, April or May, the season is Spring June, July or August, the season is Summer

valid_month = [
    'january',
    'february',
    'march',
    'april',
    'may',
    'june',
    'july',
    'august',
    'september',
    'october',
    'november',
    'desember',
]

while True:

    month = str(input('Enter the month (e.g: January): '))
    month_ready = month.lower()

    if month_ready not in valid_month:
        print('Invalid month!')
        continue

    if month_ready in ['december', 'january', 'february']:
        print('Its Winter season')

    elif month_ready in ['march', 'april', 'may']:
        print('Its Spring season')

    elif month_ready in ['june', 'july', 'august']:
        print('Its Summer season')

    elif month_ready in ['september', 'october', 'november']:
        print('Its Autumn Season')

    break

# 6. If a fruit doesn't exist in the list add the fruit to the list and print the modified list. If the fruit exists print('That fruit already exist in the list')

fruits = ['banana', 'orange', 'mango', 'lemon']

while True:

    check = input('\nEnter the fruit to the list: ').lower()

    if check in fruits:
        print('\nThat fruit already exist in the list')

    else:
        fruits.append(check)
        print('\nFruits added succesfully\n', fruits)

    choice = input('\nDo you wish to enter more fruit? (y/n): ').lower()

    if choice == 'n':
        print(f'Final list: {fruits}')
        break

    elif choice == 'y':
        continue
    else:
        print('\nChoice invalid, assuming exit')
        print(f'Final list: {fruits}')
        break


# 7.

person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}


#  Check if the person dictionary has skills key, if so print out the middle skill in the skills list.

if 'skills' in person:

    skills = person['skills']
    len_skills = (len(skills)//2)
    middle_skills = skills[len_skills]
    print(middle_skills)

else:
    print('There is no skills key')


#  Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.

if 'skills' in person:
    skills = person['skills']

    if 'Python' in skills:
        print('Yes, he has Python Skills')

    else:
        print('No, he has no Python Skills')

else:
    print('There is no skills key')


#  If a person skills has only JavaScript and React, print('He is a front end developer'), if the person skills has Node, Python, MongoDB, print('He is a backend developer'), if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), else print('unknown title') - for more accurate results more conditions can be nested!

if 'skills' in person:

    skills = set(person['skills'])
    front_end_dev = {'JavaScript', 'React'}
    back_end_dev = {'Node', 'Python', 'MongoDB'}
    fullstack = {'React', 'Node', 'MongoDB'}

    if fullstack <= skills:
        print('He is a Fullstack Dev')
    elif front_end_dev <= skills:
        print('He is a Frontend Dev')
    elif back_end_dev <= skills:
        print('He is a Backend Dev')
    else:
        print('Unknown title')

else:
    print('There is no skills key')


#  If the person is married and if he lives in Finland, print the information in the following format:
#  Asabeneh Yetayeh lives in Finland. He is married.

if person['is_married'] and person['country'] == 'Finland':
    print(
        f"{person['first_name']} {person['last_name']} lives in {person['country']}. He is married")

else:
    print('He does not live in Finland and Married')
