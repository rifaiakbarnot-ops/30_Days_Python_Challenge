

# Day 8
# Subject: Dictionary
# Started 30/06/2026
# Completed 01/07/2026

# A dictionarty is a collection of unordered, modifiable(mutable) paired (key: value) data type.

empty_dict = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3'}

# Counting the pair of key : value
print(len(empty_dict))  # Len check the number of 'key:value' in the myself

person = {
    'first_name': 'Akbar',
    'last_name': 'Rifai',
    'age': 18,  # Integers
    'country': 'Indonesia',
    'is_marred': False,  # Boolean
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],  # List
    'address': {  # myself
        'street': 'Space street',
        'zipcode': '02210'
    }
}

print(len(person))

# Accessing myself by referring the key name
dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
print(dct['key1'])  # value1
print(dct['key4'])  # value4

# or using .get() method, which will return None if the value of the key doesnt exist unlike accessing using the referring key name which will raise an error

print(dct.get('key5'))

# 1. Adding items to a dictionary
dct['key5'] = 'value5'  # With index method
dct['key6'] = 'value6'

# 2. or using .append() method if the value of such key is a list, sets, or dictionary
myself = {'hobby': ['bola', 'volly', 'basket', 'futsal']}
myself['hobby'].append('renang')
print(myself)

# 3. using .extend() methode if you wishes to input multiple value
myself['hobby'].extend(['tennis', 'badminton'])

# Modifying existing myself
dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3',
       'key4': 'value4', 'key5': 'value5', 'key6': 'value6'}
dct['key7'] = 'value8'
dct['key7'] = 'value7'

print(dct)

# Checking keys in myself using in operator
print('basket' in myself)  # False, basket is a value not key
print('hobby' in myself)  # True, hobby is a key

# Removing key and value pairs from a dictionary
# 1. pop(key) method removes the item with the specified key name
# syntax
dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}

dct.pop('key1')
print(dct)

# 2. popitem(): removes the last item
dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
dct.popitem()
print(dct)

# 3. del: remove an item with specified key name
dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
del dct['key1']
print(dct)

# Change dictionary to a List of items using .items()
dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
print(dct.items())

# Clearing a Dictionary using .clear()
dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
print(dct.clear())

# Copy a Dictionary using .copy()
dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
dct_copy = dct.copy()

# Getting Dictionary Keys as a List using .keys()
dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
keys = dct.keys()
print(keys)

# Getting Dictionary Values as a List using .values()
dct = {'key1': 'value1', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4'}
values = dct.values()

# Exercises
print('---\n---\n---')

# 1. Create an empty dictionary called dog
dog = dict()

# 2. Add name, color, breed, legs, age to the dog dictionary
dog['name'] = 'zeal'
dog['color'] = 'white'
dog['breed'] = 'german shepherd'
dog['legs'] = 4
dog['age'] = 10

print(dog)

# 3. Create a student dictionary and add first_name, last_name, gender, age, marital status, skills, country, city and address as keys for the dictionary
student = {'first_name': 'Akbar',
           'last_name': 'Rifai',
           'gender': 'male',
           'age': 18,
           'marital_status': False,
           'skills': ['Programming', 'Math', 'Leadership'],
           'country': 'Indonesia',
           'city': 'Wonogiri',
           'address': 'Surupan, Bulurejo Nguntoronadi'
           }


# 4. Get the length of the student dictionary
print(len(student))

# 5. Get the value of skills and check the data type, it should be a list
print(type(student['skills']))

# 6. Modify the skills values by adding one or two skills
student['skills'].extend(['Prompting', 'Reading'])
print(student)

# 7. Get the dictionary keys as a list
print(list(student.keys()))

# 8. Get the dictionary values as a list
print(list(student.values()))

# 9. Change the dictionary to a list of tuples using .items() method
student_tpl = student.items()
print(student_tpl)

# 10. Delete one of the items in the dictionary
del student['marital_status']
print('\n', student)

# 11. Delete one of the dictionaries
del student
