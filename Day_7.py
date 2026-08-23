

# Day 7
# Subject: Sets
# Started 27/06/2026
# Completed 30/06/2025


# Set is a collection of items. Let me take you back to your elementary or high school Mathematics lesson. The Mathematics definition of a set can be applied also in Python. Set is a collection of unordered and un-indexed distinct elements. In Python set is used to store unique items, and it is possible to find the union, intersection, difference, symmetric difference, subst, super set and disjoint set among sts.

# St dibuat dengan {} kurung kurawal

st = {'item1', 'item2', 'item3', 'item4'}
len(st)

# Checking items
print('Apakah ada item3 di dalam st?', 'item3' in st)

# Adding items
st.add('item5')
# Untuk satu item
print(st)

st.update(['item6', 'item7', 'item8'])  # Untuk beberapa item input dalam list
print(st)

# Removing items from a st
st.remove('item1')  # Remove desired items
print(st)

st.pop()  # Remove random items
removed_items = st.pop()
print(st, 'The removed item is ' + removed_items)

st.clear  # Removing all the items
print(st)

del st  # Deleting the st

# Converting list to st
lst = ['balon1', 'balon2', 'balon3', 'balon4']
st_from_lst = set(lst)
print(st_from_lst)

# Joining two sets

# 1. union() --> Return a new set
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st3 = st1.union(st2)  # st2 contents are added to st1

# 2.update() --> Insert a new set to the given set
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st1.update(st2)  # st2 contents are added to st1

# 3.the | symbol
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st3 = st1 | st2

# Intersection items (Item yang beririsan)
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
intersection_st = st1.intersection(st2)
print(intersection_st)  # Returns empty set


# Sub set dan Super set

# A = {1,2}
# B = {1,2,3}

# Subset: issubset() a <= b
# a.issubset(b) jika return True, maka semua anggota "a" ada di "b"

# Super set: issuperset() a >= b
# b.issuperset(a) jika return True, maka "b" memiliki semua anggota "a"

whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.issubset(even_numbers)  # False, because it is a super set
whole_numbers.issuperset(even_numbers)  # True

python = {'p', 'y', 't', 'h', 'o', 'n'}
dragon = {'d', 'r', 'a', 'g', 'o', 'n'}
python.issubset(dragon)     # False

# Checking the difference between two sets
# a.difference(b) or a - b

st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st1_minus_st2 = st1.difference(st2)  # Set 1 dikurangi Set 2
st2_minus_st1 = st2.difference(st1)  # Set 2 dikurangi Set 1
print(st1_minus_st2, st2_minus_st1)

# Symmetric difference
# It returns the symmetric difference between two sets. It means that it returns a set that contains all items from both sets, except items that are present in both sets, mathematically: (A\B) ∪ (B\A)

# Gampangnya komplemen dari irisan

st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
# it means (A\B)∪(B\A)
st2.symmetric_difference(st1)  # {'item1', 'item4'} : st2 ^ st1

# Joint or Disjoint sets
# If two sets do not have a common item or items we call them disjoint sets. We can check if two sets are joint or disjoint using isdisjoint() method.

# Jika dua sets tidak punya kesamaan items, mereka disebut disjoint set dan dapat dicek dengan metode .isdisjoint()

st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st2.isdisjoint(st1)  # False

# Exercises
print('----------\n----------')
# given problem

it_companies = {'Facebook', 'Google', 'Microsoft',
                'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

# 1. Find the length of set it_companies
print(len(it_companies))

# 2. Add 'Twitter' to it_companies
it_companies.add('Twitter')
print(it_companies)

# 3. Insert multiples IT companies at once
it_companies.update(['Meta', 'Microsoft', 'Git'])
print(it_companies)

# 4. Remove one of the companies
it_companies.pop()
print(it_companies)

# 5. What is the difference between remove and discard
# remove, return KeyError if the item doesnt present
# discard, works just fine even if the item doesnt present

# 6. Join A and B
C = A.union(B)

# 7. Find A intersection B
intersection_AB = A.intersection(B)

# 8. Is A subset of B
issubset_AB = A.issubset(B)

# 9. Are A and B disjoint sets
isdisjoint_AB = A.isdisjoint(B)

# 10. Join A with B and B with A
join_AB = A.update(B)
join_BA = B.update(A)

# 11. What is the symmetric difference between A and B
symmetric_dif_AB = A.symmetric_difference(B)

# 12. Delete the set
del A
del B

# 13. Convert the ages to a set and compare the length of the list and the set, which one is bigger?

convert_set = set(age)
len_set = len(convert_set)
len_list = len(age)

if len_list > len_set:
    print('The list is bigger')
elif len_list < len_set:
    print('The Set is bigger')
else:
    print('They both are big')

# 14. Explain the difference between the following data types: string, list, tuple and set

# String: Is created using single quotation or double quotation, is used to store text
# List: Is created using square bracket, is used to store multiple items and are mutable (changeable)
# Tuple: Is created using bracket, is used to store multiple items but is immutable (unchangeable)
# Sets: Is created using curly bracket, is used to store unique items and doesnt have an set order. So duplicate items will be terminated

# 15. I am a teacher and I love to inspire and teach people. How many unique words have been used in the sentence? Use the split methods and set to get the unique words.
the_text = 'I am a teacher and I love to inspire and teach people'
# ['I', 'am', 'a', 'teacher', 'and', 'I', 'love', 'to', 'inspire', 'and', 'teach', 'people']
split_text = the_text.split()
# {'am', 'to', 'love', 'teach', 'and', 'a', 'teacher', 'people', 'I', 'inspire'}
set_words = set(split_text)
unique_words = len(set_words)
print(unique_words)
