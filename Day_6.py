

# Day 6
# Subject: Tuples
# Started 11/05/2026
# Completed 27/06/2026

# syntax
empty_tuple = ()
# or using the tuple constructor
empty_tuple = tuple()

# Syntax
tpl = ('item1', 'item2', 'item3')
print(tpl)

print(len(tpl))

tuple_immutable = (1, 2, 3, 4, 5)
print(len(tuple_immutable))  # Print banyaknya item dalam list diatas

# Indexing
buah_tpl = ('apel', 'jeruk', 'kiwi', 'alpukat')
# index pertama untuk start, angka kedua berlaku untuk jumlah item yang akan diambil
print(buah_tpl[0:2])
# ('apel', 'jeruk')

print(buah_tpl[2:3])  # ('kiwi',)
# ('apel', 'jeruk', 'kiwi'), Semua item kecuali item terakhir atau dalam konteks ini [-1]
print(buah_tpl[0:-1])

# Changing types
buah_list = list(buah_tpl)
print(buah_list)

# Checking items inside tuples
check_items = 'apel' in buah_tpl
print(check_items)  # True, karena dalam buah_tpl ada item bernama 'apel'

# Joining Tuples
# syntax
tpl1 = ('item1', 'item2', 'item3')
tpl2 = ('item4', 'item5', 'item6')
tpl3 = tpl1 + tpl2

# Deleting tuples
benda = ('sabun', 'shampo', 'balon', 'pensil')
print(benda)
del benda

# Exercises

# 1. Creating empty tuple
boil = (
    'telur',
    'gandum',
    'mentega',
)

# 2. Creating tuple containing names of your family
family_anak = ('akbar', 'jihan')
family_ortu = ('ayah', "ibu")
family = family_anak + family_ortu

print(family)

# 3. How many family?
print('I have ' + str(len(family)) + " family member in my house")

# 4. Unpack siblings and parents
sibling = family[0:2]
parent = family[2:]
print(sibling)
print(parent)

# 5. Food stuff tuples
fruit = ('apple', 'orange', 'guava', 'avocado')
vegetables = ('carrot', 'tomato', 'broccoli', 'chives')
animal = ('cow', 'chicken', 'sheep', 'goat')
food_stuff_tp = fruit + vegetables + animal
print(food_stuff_tp)

food_stuff_lst = list(food_stuff_tp)
print(food_stuff_lst)

# 6. Slice out the middle terms of the tuples
middle = len(food_stuff_tp) // 2
middle_items = food_stuff_tp[middle-1:middle+1]

print(middle_items)

print("---")

# 7. Slice out the first three items, and last three items from the list
first_three = food_stuff_lst[0:3]
last_three = food_stuff_lst[-3:]
combined = first_three + last_three
print(combined)

# 8. Delete the tuples
del food_stuff_lst

# 9. Check if an items exist in tuple:
nordic_countries = ('Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden')

# a.
print('Estonia' in nordic_countries)

# b.
print('Iceland' in nordic_countries)
