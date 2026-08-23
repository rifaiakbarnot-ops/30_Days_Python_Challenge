

# Day 4 
# Subject: Strings
# Started 23/04/2026
# Completed 27/04/2026

        # String
letter = 'P'                # A string could be a single character or a bunch of texts
print(letter)               # P
print(len(letter))          # 1
greeting = 'Hello, World!'  # String could be made using a single or double quote,"Hello, World!"
print(greeting)             # Hello, World!
print(len(greeting))        # 13
sentence = "I hope you are enjoying 30 days of Python Challenge"
print(sentence)



        # Multiline String
multiline_string = '''I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python.'''
print(multiline_string)

# Another way of doing the same thing
multiline_string = """I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python."""
print(multiline_string)



        # String Concanetation (Connecting)
first_name = 'Asabeneh'
last_name = 'Yetayeh'
space = ' '
full_name = first_name  +  space + last_name
print(full_name) # Asabeneh Yetayeh
# Checking the length of a string using len() built-in function
print(len(first_name))  # 8
print(len(last_name))   # 7
print(len(first_name) > len(last_name)) # True
print(len(full_name)) # 16



        # Escape sequences

# \n: new line
# \t: Tab means(8 spaces)
# \\: Back slash
# \': Single quote (')
# \": Double quote (")

print('I hope everyone is enjoying the Python Challenge.\nAre you ?') # line break
print('Days\tTopics\tExercises') # adding tab space or 4 spaces
print('Day 1\t5\t5')
print('Day 2\t6\t20')
print('Day 3\t5\t23')
print('Day 4\t1\t35')
print('This is a backslash  symbol (\\)') # To write a backslash
print('In every programming language it starts with \"Hello, World!\"') # to write a double quote inside a single quote

# output

# I hope every one is enjoying the Python Challenge.
# Are you ?
# Days  Topics  Exercises
# Day 1	5	    5
# Day 2	6	    20
# Day 3	5	    23
# Day 4	1	    35
# This is a backslash  symbol (\)
# In every programming language it starts with "Hello, World!"



        # Old Style String Formatting (% Operator)

# %s - String (or any object with a string representation, like numbers)
# %d - Integers
# %f - Floating point numbers
# "%.number of digitsf" - Floating point numbers with fixed precision
    
# Strings only
first_name = 'Asabeneh'
last_name = 'Yetayeh'
language = 'Python'
formated_string = 'I am %s %s. I teach %s' %(first_name, last_name, language)
print(formated_string)

# Strings  and numbers
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of circle with a radius %d is %.2f.' %(radius, area) # %.2 maksutnya adalah 2 digit setelah tanda koma
print(formated_string)

python_libraries = ['Django', 'Flask', 'NumPy', 'Matplotlib','Pandas']
formated_string = 'The following are python libraries:%s' % (python_libraries)
print(formated_string) # "The following are python libraries:['Django', 'Flask', 'NumPy', 'Matplotlib','Pandas']"



        # New Style String Formatting (str.format)

first_name = 'Asabeneh'
last_name = 'Yetayeh'
language = 'Python'
formated_string = 'I am {} {}. I teach {}'.format(first_name, last_name, language)
print(formated_string)

a = 4
b = 3
print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a, b, a - b))
print('{} * {} = {}'.format(a, b, a * b))
print('{} / {} = {:.2f}'.format(a, b, a / b)) # limits it to two digits after decimal
print('{} % {} = {}'.format(a, b, a % b))
print('{} // {} = {}'.format(a, b, a // b))
print('{} ** {} = {}'.format(a, b, a ** b))

# output

"""
4 + 3 = 7
4 - 3 = 1
4 * 3 = 12
4 / 3 = 1.33
4 % 3 = 1
4 // 3 = 1
4 ** 3 = 64

"""

# Strings  and numbers
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of a circle with a radius {} is {:.2f}.'.format(radius, area) # 2 digits after decimal
print(formated_string)

memento = 'nima'
mori = 'liku'
print('{}, while you {}' .format(memento, mori))
print('%s, while you %s' %(memento, mori))

        # String Interpolation / f-Strings (Python 3.6+)

a = 4
b = 3
print(f'{a} + {b} = {a +b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')


        # Python Strings as Sequences of Characters

language = 'Python'
a,b,c,d,e,f = language # unpacking sequence characters into variables
print(a) # P
print(b) # y
print(c) # t
print(d) # h
print(e) # o
print(f) # n


print()
print()


        # Accessing Characters in Strings by Index
# Index dimulai dari angka 0, [0] berarti angka pertama.
language = 'Python'
first_letter = language[0]
print(first_letter) # P
second_letter = language[1]
print(second_letter) # y
last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter) # n

# Gunakan [-1], untuk mulai dari kanan
language = 'Python'
last_letter = language[-1]
print(last_letter) # n
second_last = language[-2]
print(second_last) # o

        # Memotong string, indeks [awal : akhir]
language = 'Python'
first_three = language[0:3] # mulai dari index 0 hingga 3, tapi 3 tidak termasuk
print(first_three) #Pyt
last_three = language[3:6]
print(last_three) # hon

# Kebalikannya
last_three = language[-3:]
print(last_three)   # hon

last_three = language[3:]
print(last_three)   # hon

        # Membalikkan string, [::-1]
salam = 'Youkoso'
print(salam[::-1]) # osokuoY

        # Melewati karakter ketika memotong string, indeks [start, stop, interval]
language = 'Python'
pto = language[0:6:2] # Bisa diskip dan pakai cara kedua 
print(pto) # Pto

bahasa = 'Indonesia'
print(bahasa[0:10:2]) # Idnsa

        # String Methods

        # .capitalize(): Mengubah awal kalimat menjadi kapital
challenge = 'thirty days of python'
print(challenge.capitalize()) # 'Thirty days of python'

        # .count(substring, start=.., end=..,): Menghitung ada berapa kata (substring) pada kalimat(string)
challenge = 'thirty days of python'
print(challenge.count('y')) # 3
print(challenge.count('y', 7, 14)) # 1, 
print(challenge.count('th')) # 2`
        
        # .endswith(): Mengecek apakah kalimat(string) diakhiri kata(substring)
challenge = 'thirty days of python'
print(challenge.endswith('on'))   # True
print(challenge.endswith('tion')) # False

        # .expandtabs(): Mengganti karakter tab (\t) dengan spasi, default spasi tab adalah 8
challenge = 'thirty\tdays\tof\tpython'
print(challenge.expandtabs())   # 'thirty  days    of      python'
print(challenge.expandtabs(10)) # 'thirty    days      of        python'

        # .find(): Menemukan kata(substring) pada kalimat(string) dari KIRI dengan hasil indeks, dan hasil [-1] ketika tidak menemukan kata tersebut
challenge = 'thirty days of python'
print(challenge.find('y'))  # 5
print(challenge.find('th')) # 0

        # .rfing(): Menemukan kata(substring) pada kalimat(string) dari KANAN dengan hasil indeks, dan hasil [-1] ketika tidak menemukan kata tersebut
challenge = 'thirty days of python'
print(challenge.rfind('y'))  # 16
print(challenge.rfind('th')) # 17

        # .format(): Mengganti tanda {} pada string dengan kata dalam kurung
first_name = 'Asabeneh'
last_name = 'Yetayeh'
age = 250
job = 'teacher'
country = 'Finland'
sentence = 'I am {} {}. I am a {}. I am {} years old. I live in {}.'.format(first_name, last_name, job, age, country)
print(sentence) # I am Asabeneh Yetayeh. I am 250 years old. I am a teacher. I live in Finland.

radius = 10
pi = 3.14
area = pi * radius ** 2
result = 'The area of a circle with radius {} is {}'.format(str(radius), str(area))
print(result) # The area of a circle with radius 10 is 314

        # .index(): Mencari substring dari kiri ke kanan, mengembalika index pertama. Error jika tidak menemukan
challenge = 'thirty days of python'
sub_string = 'da'
print(challenge.index(sub_string))  # 7
print(challenge.index(sub_string)) # error

        # .rindex(): Mencari substring dari kanan ke kiri, mengembalika index pertama. Error jika tidak menemukan
challenge = 'thirty days of python'
sub_string = 'da'
print(challenge.rindex(sub_string))  # 7
'''
print(challenge.rindex(sub_string, 9)) # error
'''
print(challenge.rindex('on', 8)) # 19

        # .isalnum(): Cek apakah semuanya merupakan alfanumerik (A-Z, a-z, 0-9)
challenge = 'ThirtyDaysPython'
print(challenge.isalnum()) # True
challenge = '30DaysPython'
print(challenge.isalnum()) # True
challenge = 'thirty days of python'
print(challenge.isalnum()) # False, space is not an alphanumeric character
challenge = 'thirty days of python 2019'
print(challenge.isalnum()) # False

        # .isalpha(): Cek apakah semuanya merupakan huruf alfabet (A-Z, a-z)
challenge = 'thirty days of python'
print(challenge.isalpha()) # False, space is once again excluded
challenge = 'ThirtyDaysPython'
print(challenge.isalpha()) # True
num = '123'
print(num.isalpha())      # False

        # .isdecimal(): Cek apakah semuanya merupakan desimal (0-9)
challenge = 'thirty days of python'
print(challenge.isdecimal())  # False
challenge = '123'
print(challenge.isdecimal())  # True
challenge = '\u00B2'
print(challenge.isdigit())   # True 
challenge = '12 3'
print(challenge.isdecimal())  # False, space not allowed

        # .isdigit(): Cek apakah semuanya merupakan angka (0-9), dan beberapa kode angka lain
challenge = 'Thirty'
print(challenge.isdigit()) # False
challenge = '30'
print(challenge.isdigit())   # True
challenge = '\u00B2'
print(challenge.isdigit())   # True

        # .isnumeric(): Sama seperti .isdigit(), tetapi mengakui simbol lain seperti ½ 
num = '10'
print(num.isnumeric()) # True
num = '\u00BD' # ½
print(num.isnumeric()) # True
num = '10.5'
print(num.isnumeric()) # False

        # .isidentifier(): Cek syarat suatu string apakah bisa menjadi variabel
challenge = '30DaysOfPython'
print(challenge.isidentifier()) # False, karna berawalan huruf
challenge = 'thirty_days_of_python'
print(challenge.isidentifier()) # True

        # .islower(): Cek apakah semua karakter di string merupakan kapitil
challenge = 'thirty days of python'
print(challenge.islower()) # True
challenge = 'Thirty days of python'
print(challenge.islower()) # False

        # .isupper(): Cek apakah semua karakter di string merupakan kapital
challenge = 'thirty days of python'
print(challenge.isupper()) #  False
challenge = 'THIRTY DAYS OF PYTHON'
print(challenge.isupper()) # True

        # .join(): Menggabungkan beberapa kata menjadi satu string, dengan konjungsi yang disesuaikan
web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = ' '.join(web_tech)
print(result) # 'HTML CSS JavaScript React'
web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
result = '# '.join(web_tech)
print(result) # 'HTML# CSS# JavaScript# React'

        # .strip(): Menghapus huruf pada kalimat sesuai dengan huruf yang di kurung
challenge = 'thirty days of pythoonnn'
print(challenge.strip('noth')) # 'irty days of py'

        # .replace(): Mengganti kata dengan kata lain
challenge = 'thirty days of python'
print(challenge.replace('python', 'coding')) # 'thirty days of coding'

        # .split(): Memisahkan kata dalam kalimat
challenge = 'thirty days of python'
print(challenge.split()) # ['thirty', 'days', 'of', 'python']
challenge = 'thirty, days, of, python'
print(challenge.split(', ')) # ['thirty', 'days', 'of', 'python']

        # .title(): Kapitalisasi awal kata
challenge = 'thirty days of python'
print(challenge.title()) # Thirty Days Of Python

        # .swapcase(): Menukar kapital dengan kapitil, dan sebaliknya
challenge = 'thirty days of python'
print(challenge.swapcase())   # THIRTY DAYS OF PYTHON
challenge = 'Thirty Days Of Python'
print(challenge.swapcase())  # tHIRTY dAYS oF pYTHON

        # .startswith(): Mengecek apakah awal kalimat dimulai dengan kata yang dipilih
challenge = 'thirty days of python'
print(challenge.startswith('thirty')) # True
challenge = '30 days of python'
print(challenge.startswith('thirty')) # False

print()
print()
print()


                # Latihan

        # 1) Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
latihan_1 = ['Thirthy', 'Days', 'Of', 'Python']
gabungan_1 = ' '.join(latihan_1)
print(gabungan_1)
        
        # 2) Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
latihan_2 = ['Coding', 'For', 'All']
gabungan_2 = ' '.join(latihan_2)
print(gabungan_2)

        # 3) Declare a variable named company and assign it to an initial value "Coding For All".
company = 'Coding For All'

        # 4) Print the variable company using print().
print(company)

        # 5) Print the length of the company string using len() method and print().
print(len(company))

        # 6) Change all the characters to uppercase letters using upper() method.
print(company.upper())

        # 7) Change all the characters to lowercase letters using lower() method.
print(company.lower())

        # 8) Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All.
print(company.capitalize(), company.title(), company.swapcase())

        # 9) Cut(slice) out the first word of Coding For All string.
premis_9 = company.split()[1:]
print(premis_9) # --> ['For', 'All'] harus di join

# Jadi dibawah
print(' '.join(company.split()[1:]))

        # 10) Check if Coding For All string contains a word Coding using the method index, find or other methods.
check_10 = company.index('Coding')
print('Kata Coding ada di kata ke', check_10 + 1)

        # 11) Replace the word coding in the string 'Coding For All' to Python.
ganti_11 = company.replace('Coding', 'Python')
print(ganti_11)

        # 12) Change "Python for Everyone" to "Python for All" using the replace method or other methods.
hebatt = 'Python for Everyone'
ganti_12 = hebatt.replace('Everyone', 'All')
print(ganti_12)

        # 13) Split the string 'Coding For All' using space as the separator (split()) .
split_13 = company.split()
print(split_13)

        # 14) "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.
perusahaan = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
split_14 = perusahaan.split(', ')
print(split_14)

        # 15) What is the character at index 0 in the string Coding For All.
indeks_15 = company[0]
print(indeks_15) # C

        # 16) What is the last index of the string Coding For All.
print(company[-1]) # l

        # 17) What character is at index 10 in "Coding For All" string.
print(company[10]) # Spasi

        # 18) Create an acronym or an abbreviation for the name 'Python For Everyone'.
kalimat = 'Python For Everyone'
kata = kalimat.split()
akronim = kata[0][0] + kata[1][0] + kata[2][0] # indeks pertama menyatakan urutan kata, indeks kedua menyatakan urutan huruf
print(akronim) # PFA

        # 19) Create an acronym or an abbreviation for the name 'Coding For All'.
kalimat_19 = 'Coding For All'
kata_19 = kalimat_19.split()
akronim_19 = kata_19[0][0] + kata_19[1][0] + kata_19[2][0]
print(akronim_19) # CFA

        # 20) Use index to determine the position of the first occurrence of C in Coding For All.
print(company.index('C')) # 0

        # 21) Use index to determine the position of the first occurrence of F in Coding For All.
print(company.index('F')) # 7

        # 22) Use rfind to determine the position of the last occurrence of l in Coding For All People.
company_new = 'Coding For All People'
print(company_new.rfind('l')) # 19
    
        # 23) Use index or find to find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
clausa_23 = 'You cannot end a sentence with because because because is a conjunction'
print(clausa_23.index('because'))

        # 24) Use rindex to find the position of the last occurrence of the word because in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
print(clausa_23.rfind('because'))

        # 25) Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
awal = clausa_23.find('because')
akhir = clausa_23.find('is') - 1
print(clausa_23[awal:akhir])

        # 26) Find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
print(clausa_23.find('because'))

        # 27) Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
awal = clausa_23.find('because')
akhir = clausa_23.find('is') - 1
print(clausa_23[awal:akhir])

        # 28) Does 'Coding For All' start with a substring Coding?
print(company.startswith('Coding'))

        # 29) Does 'Coding For All' end with a substring coding?
print(company.endswith('Coding'))

        # 30) '   Coding For All      '  , remove the left and right trailing spaces in the given string.
teks_30 = '   Coding For All      '
print(teks_30.strip())

        # 31) Which one of the following variables return True when we use the method isidentifier():
'''
30DaysOfPython
thirty_days_of_python
'''
var_1 = '30DaysOfPython'
var_2 = 'thirty_days_of_python'
check_1 = var_1.isidentifier()
check_2 = var_2.isidentifier()
if check_1 == True:
    print("First Variable is True")
else:
    print('Second variable is True')

        # 32) The following list contains the names of some of python libraries: ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.
list_32 = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(' # '.join(list_32))

        # 33) Use the new line escape sequence to separate the following sentences.
'''
I am enjoying this challenge.
I just wonder what is next.
'''
print('I am enjoying this challenge.\nI just wonder what is next.')

        # 34) Use a tab escape sequence to write the following lines.
print('Name      \tAge     \tCountry   \tCity\nAsabeneh  \t250     \tFinland   \tHelsinki')

        # 35) Use the string formatting method to display the following:
radius = 10
area = int(3.14 * radius ** 2)
'The area of a circle with radius 10 is 314 meters square.'
print('The area of a circle with radius {} is {} meters square.'.format(radius, area))

        # 36) Make the following using string formatting methods:
'''
8 + 6 = 14
8 - 6 = 2
8 * 6 = 48
8 / 6 = 1.33
8 % 6 = 2
8 // 6 = 1
8 ** 6 = 262144
'''

a = 8
b = 6

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b:.2f}")
print(f"{a} % {b} = {a % b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} ** {b} = {a ** b}")


print(company[::-1])