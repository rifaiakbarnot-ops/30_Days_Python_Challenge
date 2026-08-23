

# Day 10
# Subject: Loops
# Started 02/07/2026
# Completed 12/07/2026


# Life is full of routines. In programming we also do lots of repetitive tasks. In order to handle repetitive task programming languages use loops. Python programming language also provides the following types of two loops:

# While Loop
# We use the reserved word while to make a while loop. It is used to execute a block of statements repeatedly until a given condition is satisfied. When the condition becomes false, the lines of code after the loop will be continued to be executed.

#   # syntax
# while condition:
#     code goes here

from countries_data import countries_data

count = 0
while count < 5:
    print(count)  # 0 1 2 3 4
    count = count + 1

# syntax
# while condition:
#     code goes here
# else:
#     code goes here

count = 0
while count < 5:
    print(count)  # 0 1 2 3 4
    count = count + 1
else:
    print(count)  # 5


# Break and Continue - Part 1
# Break: We use break when we like to get out of or stop the loop.

# syntax
# while condition:
#     code goes here
#     if another_condition:
#         break

count = 0
while count < 5:
    print(count)  # Print 0 1 2
    count = count + 1
    if count == 3:  # Stop at count 3, but doesnt print it
        break

# Continue: With the continue statement we can skip the current iteration, and continue with the next:
  # syntax
# while condition:
#     code goes here
#     if another_condition:
#         continue

count = 0
while count < 5:
    if count == 3:
        count += 1
        continue
    print(count)
    count = count + 1

# For loop
# A for keyword is used to make a for loop, similar with other programming languages, but with some syntax differences. Loop is used for iterating over a sequence (that is either a list, a tuple, a dictionary, a set, or a string).

# syntax
# for iterator in lst:
#     code goes here

numbers = ['1', '2', '3', '4', '5']
for num in numbers:
    print(num)

# for iterator in string
language = 'Python'
for letter in language:
    print(letter)

for i in range(len(language)):
    print(language[i])

# for iterator in tuple
numbers = (0, 1, 2, 3, 4, 5)
for number in numbers:
    print(number)

# for iterator in dictionary, it will gives the key
person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_marred': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}

for key in person:
    print(key)

for key, value in person.items():
    print(key, value)  # this way we get both keys and values printed out

# for iterator in set
it_companies = {'Facebook', 'Google', 'Microsoft',
                'Apple', 'IBM', 'Oracle', 'Amazon'}
for company in it_companies:
    print(company)


# Break and Continue - Part 2
# Short reminder: Break: We use break when we want to stop our loop before it is completed.

# syntax
# for iterator in sequence:
#     code goes here
#     if condition:
#         break

numbers = (0, 1, 2, 3, 4, 5)
for number in numbers:
    print(number)
    if number == 3:
        break

# Continue: We use continue when we want to skip some of the steps in the iteration of the loop.

# syntax
# for iterator in sequence:
#     code goes here
#     if condition:
#         continue

numbers = (0, 1, 2, 3, 4, 5)
for number in numbers:
    print(number)
    if number == 3:
        continue
    # for short hand conditions need both if and else statements
    print('Next number should be ', number +
          1) if number != 5 else print("loop's end")
print('outside the loop')

# The Range Function
# The range() function is used to return a list of numbers. The range(start, end, step) takes three parameters: starting, ending and increment. By default it starts from 0 and the increment is 1. The range sequence needs at least 1 argument (end). Creating sequences using range

# range(Mulai dari angka, Selesai sebelum angka, Jarak antar angka)


# syntax
# for iterator in range(start, end, step):

lst = list(range(11))
print(lst)  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# 2 arguments indicate start and end of the sequence, step set to default 1
st = set(range(1, 11))
print(st)  # {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

lst = list(range(0, 11, 2))
print(lst)  # [0, 2, 4, 6, 8, 10]
st = set(range(0, 11, 2))
print(st)  # {0, 2, 4, 6, 8, 10}

# for backward from start to end
lst = list(range(11, 0, -2))
print(lst)  # [11,9,7,5,3,1]


# Nested For Loop

# syntax
# for x in y:
#     for t in x:
#         print(t)

person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_marred': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}
for key in person:
    if key == 'skills':
        for skill in person['skills']:
            print(skill)

# For else
# If we want to execute some message when the loop ends, we use else.


# syntax
# for iterator in range(start, end, step):
#     do something
# else:
#     print('The loop ended')

for number in range(11):
    print(number)   # prints 0 to 10, not including 11
else:
    print('The loop stops at', number)

# Pass

# In python when statement is required (after semicolon), but we don't like to execute any code there, we can write the word pass to avoid errors. Also we can use it as a placeholder, for future statements.

for number in range(6):
    pass

# Exercises

print('\n\n\n\n\n')

# 1. Iterate 0 to 10 using for loop, do the same using while loop.

for i in range(11):
    print(i)


a = 0
while a < 10:
    print(a)
    a += 1
else:
    print(a, '\n')

# 2. Iterate 10 to 0 using for loop, do the same using while loop.

for i in range(10, 0, -1):
    print(i)

i = 10
while i > 0:
    print(i)
    i = i - 1

# 3. Write a loop that makes seven calls to print(), so we get on the output the following triangle:

  #
  ##
  ###
  ####
  #####
  ######
  #######

for i in range(1, 8):
    print('#' * i)

# 4. Use nested loops to create the following:

# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #

for i in range(8):
    for j in range(8):
        print('#', end=' ')
    print()

# 5. Print the following pattern:

# 0 x 0 = 0
# 1 x 1 = 1
# 2 x 2 = 4
# 3 x 3 = 9
# 4 x 4 = 16
# 5 x 5 = 25
# 6 x 6 = 36
# 7 x 7 = 49
# 8 x 8 = 64
# 9 x 9 = 81
# 10 x 10 = 100

for a in range(11):
    print(f'{a} x {a} = {a*a}')

# 6. Iterate through the list, ['Python', 'Numpy','Pandas','Django', 'Flask'] using a for loop and print out the items.

list_ = ['Python', 'Numpy', 'Pandas', 'Django', 'Flask']
for i in list_:
    print(i)

# 7. Use for loop to iterate from 0 to 100 and print only even numbers

for i in range(0, 101):
    if i % 2 == 0:
        print(i)

# 8. Use for loop to iterate from 0 to 100 and print only odd numbers

for i in range(1, 101):
    if i % 2 == 1:
        print(i)

# 9. Use for loop to iterate from 0 to 100 and print the sum of all numbers.
print('\n')

sum = 0
for i in range(0, 101):
    if i == 100:
        sum = sum + i
        print(f'The sum of all number is {sum}')
    sum = sum + i

# 10. Use for loop to iterate from 0 to 100 and print the sum of all evens and the sum of all odds.

sum_odds = 0
sum_even = 0
for i in range(101):
    if i % 2 == 0:
        sum_even += i
    else:
        sum_odds += i
print(
    f'The sum of all evens is {sum_even}. And the sum of all odds is {sum_odds}.')

# 11. Go to the data folder and use the countries.py file. Loop through the countries and extract all the countries containing the word land.

countries = [

    'Afghanistan',
    'Albania',
    'Algeria',
    'Andorra',
    'Angola',
    'Antigua and Barbuda',
    'Argentina',
    'Armenia',
    'Australia',
    'Austria',
    'Azerbaijan',
    'Bahamas',
    'Bahrain',
    'Bangladesh',
    'Barbados',
    'Belarus',
    'Belgium',
    'Belize',
    'Benin',
    'Bhutan',
    'Bolivia',
    'Bosnia and Herzegovina',
    'Botswana',
    'Brazil',
    'Brunei',
    'Bulgaria',
    'Burkina Faso',
    'Burundi',
    'Cabo Verde',
    'Cambodia',
    'Cameroon',
    'Canada',
    'Central African Republic',
    'Chad',
    'Chile',
    'China',
    'Colombia',
    'Comoros',
    'Congo, Democratic Republic of the',
    'Congo, Republic of the',
    'Costa Rica',
    "Côte d'Ivoire",
    'Croatia',
    'Cuba',
    'Cyprus',
    'Czech Republic',
    'Denmark',
    'Djibouti',
    'Dominica',
    'Dominican Republic',
    'East Timor (Timor-Leste)',
    'Ecuador',
    'Egypt',
    'El Salvador',
    'Equatorial Guinea',
    'Eritrea',
    'Estonia',
    'Eswatini',
    'Ethiopia',
    'Fiji',
    'Finland',
    'France',
    'Gabon',
    'Gambia',
    'Georgia',
    'Germany',
    'Ghana',
    'Greece',
    'Grenada',
    'Guatemala',
    'Guinea',
    'Guinea-Bissau',
    'Guyana',
    'Haiti',
    'Honduras',
    'Hungary',
    'Iceland',
    'India',
    'Indonesia',
    'Iran',
    'Iraq',
    'Ireland',
    'Israel',
    'Italy',
    'Jamaica',
    'Japan',
    'Jordan',
    'Kazakhstan',
    'Kenya',
    'Kiribati',
    'Korea, North',
    'Korea, South',
    'Kuwait',
    'Kyrgyzstan',
    'Laos',
    'Latvia',
    'Lebanon',
    'Lesotho',
    'Liberia',
    'Libya',
    'Liechtenstein',
    'Lithuania',
    'Luxembourg',
    'Madagascar',
    'Malawi',
    'Malaysia',
    'Maldives',
    'Mali',
    'Malta',
    'Marshall Islands',
    'Mauritania',
    'Mauritius',
    'Mexico',
    'Micronesia',
    'Moldova',
    'Monaco',
    'Mongolia',
    'Montenegro',
    'Morocco',
    'Mozambique',
    'Myanmar',
    'Namibia',
    'Nauru',
    'Nepal',
    'Netherlands',
    'New Zealand',
    'Nicaragua',
    'Niger',
    'Nigeria',
    'North Macedonia',
    'Norway',
    'Oman',
    'Pakistan',
    'Palau',
    'Palestine',
    'Panama',
    'Papua New Guinea',
    'Paraguay',
    'Peru',
    'Philippines',
    'Poland',
    'Portugal',
    'Qatar',
    'Romania',
    'Russia',
    'Rwanda',
    'Saint Kitts and Nevis',
    'Saint Lucia',
    'Saint Vincent and the Grenadines',
    'Samoa',
    'San Marino',
    'Sao Tome and Principe',
    'Saudi Arabia',
    'Senegal',
    'Serbia',
    'Seychelles',
    'Sierra Leone',
    'Singapore',
    'Slovakia',
    'Slovenia',
    'Solomon Islands',
    'Somalia',
    'South Africa',
    'South Sudan',
    'Spain',
    'Sri Lanka',
    'Sudan',
    'Suriname',
    'Sweden',
    'Switzerland',
    'Syria',
    'Tajikistan',
    'Tanzania',
    'Thailand',
    'Togo',
    'Tonga',
    'Trinidad and Tobago',
    'Tunisia',
    'Turkey',
    'Turkmenistan',
    'Tuvalu',
    'Uganda',
    'Ukraine',
    'United Arab Emirates',
    'United Kingdom',
    'United States',
    'Uruguay',
    'Uzbekistan',
    'Vanuatu',
    'Vatican City',
    'Venezuela',
    'Vietnam',
    'Yemen',
    'Zambia',
    'Zimbabwe'
]

for country in countries:
    if 'land' in country:
        print(country)

# 12. This is a fruit list, ['banana', 'orange', 'mango', 'lemon'] reverse the order using loop.

fruits = ['banana', 'orange', 'mango', 'lemon']
reversed_fruits = []

for fruit in range(len(fruits) - 1, -1, -1):
    reversed_fruits.append(fruits[fruit])
print(reversed_fruits)

# 13.
# What are the total number of languages in the data


# A.
languages = set()

for countries in countries_data:
    for language in countries['languages']:
        languages.add(language)

print(len(languages))


# B. Find the ten most spoken languages from the data

country_languages = {}

for country in countries_data:
    for language in country['languages']:
        if language in country_languages:
            country_languages[language] += 1
        else:
            country_languages[language] = 1

for i in range(10):
    max_count = 0
    max_language = ''

    for language in country_languages:
        if country_languages[language] > max_count:
            max_count = country_languages[language]
            max_language = language
    print(max_language, max_count)
    del country_languages[max_language]


# C. Find the ten most populated countries in the world

country_pop = {}

for country in countries_data:  # Mengecek setiap dictionary negara dari list countries_data
    # Menambahkan dictionary baru ke country_pop yang berupa {nama negara : populasi}
    country_pop[country['name']] = country['population']

for i in range(10):  # Mencari 10 negara dengan populasi terbesar

    max_pop = 0  # Memberi nilai awal populasi
    max_country = ''  # Memberi nilai awal nama negara

    for country in country_pop:  # Mengecek setiap key dan values pada dictionary

        # Jika populasi negara saat ini lebih dari yang ada sebelumnya
        if country_pop[country] > max_pop:

            # Mengganti nilai populasi dengan nilai baru
            max_pop = country_pop[country]
            max_country = country  # Mengganti negara dengan negara baru

    print(max_country, max_pop)  # Print hasil
    # Menghapus negara dengan populasi terbesar yang baru dipilih agar dapat mencari negara dengan populasi terbesar selanjutnya
    del country_pop[max_country]


# 14. Cek kota dengan siswa terbanyak
students = [
    {"name": "Akbar", "city": "Solo"},  # Student
    {"name": "Budi", "city": "Jakarta"},  # Student
    {"name": "Citra", "city": "Solo"},  # Student
    {"name": "Dina", "city": "Bandung"},  # Student
    {"name": "Eka", "city": "Jakarta"},  # Student
    {"name": "Farhan", "city": "Solo"},  # Student
    {"name": "Gina", "city": "Bandung"},  # Student
]

kota_count = {}

for student in students:
    city = student['city']
    if city in kota_count:
        kota_count[city] += 1
    else:
        kota_count[city] = 0

for i in range(1):
    max_kota = 0
    nama_kota = ''

    for kota in kota_count:
        if kota_count[kota] > max_kota:
            max_kota = kota_count[kota]
            nama_kota = kota

print(
    f'Kota dengan siswa terbanyak adalah {nama_kota}, dengan jumlah siswa sebanyak {max_kota}')

# 15. Cetak 3 siswa nilai tertinggi

students = [
    {"name": "Akbar", "score": 85},
    {"name": "Budi", "score": 92},
    {"name": "Citra", "score": 78},
    {"name": "Dina", "score": 96},
    {"name": "Eka", "score": 90},
]

nilai_dict = {}

for siswa in students:
    # Hasil  {'Akbar': 85, 'Budi': 92, 'Citra': 78, 'Dina': 96, 'Eka': 90}sss
    nilai_dict[siswa['name']] = siswa['score']

for i in range(3):

    nilai_awal = 0
    siswa_terbaik = ''

    for siswa in nilai_dict:
        if nilai_dict[siswa] > nilai_awal:
            nilai_awal = nilai_dict[siswa]
            siswa_terbaik = siswa
    print(siswa_terbaik, nilai_awal)
    del nilai_dict[siswa_terbaik]

# 16. Hitung produk terlaris
sales = [
    {"product": "Laptop"},
    {"product": "Mouse"},
    {"product": "Keyboard"},
    {"product": "Laptop"},
    {"product": "Mouse"},
    {"product": "Laptop"},
    {"product": "Monitor"},
    {"product": "Keyboard"},
    {"product": "Laptop"},
]

jumlah_produk = {}

for produk in sales:
    product = produk['product']
    if product in jumlah_produk:
        jumlah_produk[product] += 1
    else:
        jumlah_produk[product] = 1

for i in range(1):

    terlaris = 0
    benda_terlaris = ''
    for produk in jumlah_produk:
        if jumlah_produk[produk] > terlaris:
            terlaris = jumlah_produk[produk]
            benda_terlaris = produk
print(f'Benda terlaris adalah {benda_terlaris} sebanyak {terlaris} buah')


# 17. Hitung berapa kali setiap genre muncul.

library = [
    {
        "title": "Python",
        "genres": ["Programming", "Education"]
    },
    {
        "title": "AI",
        "genres": ["Technology", "Education"]
    },
    {
        "title": "Math",
        "genres": ["Education"]
    },
    {
        "title": "Web",
        "genres": ["Programming"]
    }
]

genres_dict = {}

for book in library:
    for genre in book['genres']:
        if genre in genres_dict:
            genres_dict[genre] += 1
        else:
            genres_dict[genre] = 1
print(genres_dict)

for i in range(3):
    title_count = ''
    count_pop = 0

    for genre in genres_dict:
        if genres_dict[genre] > count_pop:
            count_pop = genres_dict[genre]
            title_count = genre
    print(title_count, count_pop)
    del genres_dict[title_count]

# 18. Cetak dua skill terpopuler
employees = [
    {
        "name": "Andi",
        "skills": ["Python", "SQL"]
    },
    {
        "name": "Budi",
        "skills": ["Python", "Java"]
    },
    {
        "name": "Citra",
        "skills": ["SQL", "Excel"]
    },
    {
        "name": "Dina",
        "skills": ["Python", "Excel"]
    },
    {
        "name": "Eka",
        "skills": ["Java", "SQL"]
    }
]

skill_dict = {}

for employee in employees:
    for skill in employee['skills']:
        if skill in skill_dict:
            skill_dict[skill] += 1
        else:
            skill_dict[skill] = 1

for i in range(2):
    popular_skill = ""
    popular_count = 0

    for lang in skill_dict:
        if skill_dict[lang] > popular_count:
            popular_count = skill_dict[lang]
            popular_skill = lang
    print(
        f'The number {i + 1} most popular skill is {popular_skill}, with {popular_count} user')
    del skill_dict[popular_skill]


# 19. Final exercises

courses = [
    {
        "course": "Python",
        "students": [
            {"name": "Akbar", "score": 88},
            {"name": "Budi", "score": 75},
            {"name": "Citra", "score": 92}
        ]
    },
    {
        "course": "Database",
        "students": [
            {"name": "Akbar", "score": 95},
            {"name": "Dina", "score": 81},
            {"name": "Eka", "score": 90}
        ]
    },
    {
        "course": "Algorithm",
        "students": [
            {"name": "Budi", "score": 84},
            {"name": "Citra", "score": 89},
            {"name": "Farhan", "score": 93}
        ]
    }
]

# A. Hitung jumlah mahasiswa pada setiap mata kuliah

matkul_set = {}
for course in courses:
    judul = course['course']
    banyak_mahasiswa = len(course['students'])
    matkul_set[judul] = banyak_mahasiswa
print(matkul_set)

# B. B. Hitung berapa kali setiap mahasiswa muncul

mahasiswa_muncul = {}

for course in courses:
    for data in course['students']:

        print(data['name'])

        if data['name'] in mahasiswa_muncul:
            mahasiswa_muncul[data['name']] += 1
        else:
            mahasiswa_muncul[data["name"]] = 1
print(mahasiswa_muncul)

# C. Tampilkan 3 mahasiswa yang paling sering muncul

for i in range(3):
    kehadiran = 0
    nama_mahasiswa = ''

    for mahasiswa in mahasiswa_muncul:

        if mahasiswa_muncul[mahasiswa] > kehadiran:
            kehadiran = mahasiswa_muncul[mahasiswa]
            nama_mahasiswa = mahasiswa

    print(nama_mahasiswa, kehadiran)
    del mahasiswa_muncul[nama_mahasiswa]


# D. Hitung rata-rata nilai setiap mata kuliah

rata_rata_dict = {}

for course in courses:

    judul = course['course']
    total = 0
    jumlah_data = 0

    for data in course['students']:
        jumlah_data += 1
        total += data['score']
    rata_rata_dict[judul] = total / jumlah_data

print(rata_rata_dict)


rata_rata_dict[judul] = ...  # nilai_rata_rata


# E. Cari mahasiswa dengan nilai tertinggi di seluruh data


course_terbaik = ''
mahasiswa_terbaik = ''
nilai_terbaik = 0

for course in courses:
    for data in course['students']:

        if data['score'] > nilai_terbaik:

            course_terbaik = course['course']
            mahasiswa_terbaik = data['name']
            nilai_terbaik = data['score']

print(course_terbaik, mahasiswa_terbaik, nilai_terbaik)
