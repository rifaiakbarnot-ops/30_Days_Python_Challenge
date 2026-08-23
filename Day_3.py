

# Day 3
# Subject: Operators
# Started 22/04/2026
# Completed 23/04/2026

# Hell yeahhh 🔥🔥

        # Arithmetic Operations in Python


# Integers
print('Addition: ', 1 + 2)        # 3
print('Subtraction: ', 2 - 1)     # 1
print('Multiplication: ', 2 * 3)  # 6
print ('Division: ', 4 / 2)       # 2.0  Division in Python gives floating number
print('Division: ', 6 / 2)        # 3.0         
print('Division: ', 7 / 2)        # 3.5
print('Division without the remainder: ', 7 // 2)   # 3,  gives without the floating number or without the remaining
print ('Division without the remainder: ',7 // 3)   # 2
print('Modulus: ', 3 % 2)         # 1, Gives the remainder
print('Exponentiation: ', 2 ** 3) # 8 it means 2 * 2 * 2

# Floating numbers
print('Floating Point Number, PI', 3.14)
print('Floating Point Number, gravity', 9.81)

# Complex numbers
print('Complex number: ', 1 + 1j)
print('Multiplying complex numbers: ',(1 + 1j) * (1 - 1j))

# Declaring a and b as an variable
a = 3 #int(input('Masukkan Angka Pertama: '))
b = 4 #int(input('Masukkan Angka Kedua: '))

total = a + b
subs = a - b
mult = a * b
div = a / b
pow = a ** b
floor = a // b
mod = a % b

print('Total: ', total)
print('Subs: ', subs)
print('Mult: ', mult)
print('Div: ', div)
print('Pow: ', pow)
print('Mod: ', mod)
print('Floor: ', floor)
print(str(a), "+", str(b))

# Calculating area of a rectangle (Persegi panjang)
p = 10 #meters
q = 15 #meters

area_rect = p * q
print(area_rect,'m')


            # Comparing two values
print(3 > 2)     # True, because 3 is greater than 2
print(3 >= 2)    # True, because 3 is greater than 2
print(3 < 2)     # False,  because 3 is greater than 2
print(2 < 3)     # True, because 2 is less than 3
print(2 <= 3)    # True, because 2 is less than 3
print(3 == 2)    # False, because 3 is not equal to 2
print(3 != 2)    # True, because 3 is not equal to 2
print(len('mango') == len('avocado'))  # False
print(len('mango') != len('avocado'))  # True
print(len('mango') < len('avocado'))   # True
print(len('milk') != len('meat'))      # False
print(len('milk') == len('meat'))      # True
print(len('tomato') == len('potato'))  # True
print(len('python') > len('dragon'))   # False


        # Comparing something gives either a True or False

print('True == True: ', True == True)
print('True == False: ', True == False)
print('False == False:', False == False)

# is: Returns true if both variables are the same object(x is y)
# is not: Returns true if both variables are not the same object(x is not y)
# in: Returns True if the queried list contains a certain item(x in y)
# not in: Returns True if the queried list doesn't have a certain item(x not in y)

print('1 is 1', 1 is 1)                   # True - because the data values are the same
print('1 is not 2', 1 is not 2)           # True - because 1 is not 2
print('A in Asabeneh', 'A' in 'Asabeneh') # True - A found in the string
print('B not in Asabeneh', 'B' in 'Asabeneh') # False - there is no uppercase B
print('coding' in 'coding for all') # True - because coding for all has the word coding
print('a in an:', 'a' in 'an')      # True
print('4 is 2 ** 2:', 4 is 2 ** 2)   # True

print(2**3 is 8) # Akan menghasilkan True

            # And, or, not

    # And = Jika salah satu pernyataan salah maka dinyatakan (False). Jika keduanya benar baru dinyatakan (True).

print(3 > 2 and 4 > 3) # True - because both statements are true
print(3 > 2 and 4 < 3) # False - because the second statement is false
print(3 < 2 and 4 < 3) # False - because both statements are false
print('True and True: ', True and True)

    # Or = Jika salah satu pernyataan benar, maka dinyatakan (True). Dan dinyatakan (False) hanya jika keduanya salah.
print(3 > 2 or 4 > 3)  # True - because both statements are true
print(3 > 2 or 4 < 3)  # True - because one of the statements is true
print(3 < 2 or 4 < 3)  # False - because both statements are false
print('True or False:', True or False)

    # Not = Membalikkan suatu pernyataan, jika true maka menjadi false dan sebaliknya
print(not 3 > 2)     # False - because 3 > 2 is true, then not True gives False
print(not True)      # False - Negation, the not operator turns true to false
print(not False)     # True
print(not not True)  # True
print(not not False) # False

print()
print('Percobaan mandiri: ')
if 8 * 8 is 68:
    print('Correct')
else:
    print('Incorrect')

print(8**2 == 14)
print(not(3>=2))
print(2<0 or 13**2 == 161)

print()



            # Latihan
umur = 18
tinggi_badan = 169.5

j = (-1)**0.5 # imajiner
imajiner = 2 + j

    # Write a script that prompts the user to enter base and height of the triangle and calculate an area of this triangle (area = 0.5 x b x h).
alas_segitiga = int(input('Masukkan alas segitiga dalam meter: '))
tinggi_segitiga = int(input('Masukkan tinggi segitiga dalam meter: '))
luas_segitiga = 0.5 * alas_segitiga * tinggi_segitiga
print('Luas segitga adalah: ' + str(int(luas_segitiga)) + "m" )

    # Write a script that prompts the user to enter side a, side b, and side c of the triangle. Calculate the perimeter of the triangle (perimeter = a + b + c).
a = int(input('Masukkan sisi pertama: '))
b = int(input('Masukkan sisi kedua: '))
c = int(input('Masukkan sisi ketiga: '))
keliling_segitiga = a + b + c
print('Keliling segitiga adalah: ' + str(keliling_segitiga) + 'm')

    # Get length and width of a rectangle using prompt. Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))
panjang_persegi_panjang = int(input('Masukkan panjang persegi panjang: '))
lebar_persegi_panjang = int(input('Masukkan lebar persegi panjang: '))
luas_persegi = panjang_persegi_panjang * lebar_persegi_panjang
print('Luas dari persegi panjangmu adalah: ',  str(luas_persegi), "m")

    # Get radius of a circle using prompt. Calculate the area (area = pi x r x r) and circumference (c = 2 x pi x r) where pi = 3.14.
radius = int(input('Masukkan jari-jari lingkaran: '))
luas_lingkaran = 3.14 * (radius)**2
keliling_lingkaran = 2 * 3.14 * radius
print('Luas lingkaranmu adalah:', str(luas_lingkaran) + 'm dan kelilingnya adalah: ', str(keliling_lingkaran) + "m" )

    # Calculate the slope, x-intercept and y-intercept of y = 2x -2

# Untuk titik potong x1, dimana y1 = 0
# 0 = 2*x - 2
x1 = 2/2
y1 = 0

# untuk titik potong y2, dimana x2 = 0
# y = 0 - 2
x2 = 0
y2 = 0 - 2

titik_potong_pertama = (x1, y1, x2, y2)
kemiringan_garis = (y2 - y1) / (x2 - x1)
print("Jadi kemiringan garismu adalah: " + str(int(kemiringan_garis)), "m")

    # Slope is (m = y2-y1/x2-x1). Find the slope and Euclidean distance between point (2, 2) and point (6,10)
xx1 = 2
yy1 = 2
xx2 = 6
yy2 = 10

kemiringan_titik = (yy2 - yy1) / (xx2 - xx1)
jarak_dua_titik = ((yy2 - yy1)**2 + (xx2 - xx1)**2)**0.5
print('Dua titik itu mempunyai kemiringan: ' + str(int(kemiringan_titik)), "dan jarak kedua titik: " + str(int(jarak_dua_titik)))

    # Comparing slopes
print("Apakah kemiringan tipot garis y = 2x - 2, dengan titik (2,2) dan (6,10) sama: " + str(kemiringan_garis == kemiringan_titik))
if (kemiringan_garis == kemiringan_titik) == True:    
    print("Benar")

    # Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.

# Cara 1:
for x in range (-10, 10):
    y = x**2 + 6*x + 9
    if y == 0:
        print('Titik potong sumbu y adalah disaat x nya : ', x)

# Cara 2:
hasil = [x for x in range(-10,11) if x**2 + 6*x + 9 == 0]
print(hasil)

    # Find the length of 'python' and 'dragon' and make a falsy comparison statement.
exercise_12 = (len('python') != len('dragon'))
if exercise_12 == False:
    print('Panjang kata "python" dan "dragon" tidak sama')
        # print('Apakah panjang kata "python" tidak sama dengan "dragon" ? ', exercise_12)

    # Use and operator to check if 'on' is found in both 'python' and 'dragon'
if 'on' in 'python' and 'on' in 'dragon':
    print('Kata "on" terdapat di kedua kata "python" dan "dragon"')
else:
    print('Kata "on" tidak terdapat di kedua kata "python" dan "dragon"')

    # I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence.
if 'jargon' in 'I hope this course is not full of jargon':
    print(True)
else:
    print(False)

    # 15) There is no 'on' in both dragon and python
exercise_15 = 'on' not in 'python' and 'on' not in 'dragon'
print("There is no 'on' in both dragon and python:", exercise_15)

    # 16) Find the length of the text python and convert the value to float and convert it to string
length_python = len('python')
print(str(float(length_python)))

    # 17) Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
# Using modulus (%)
moduled_number = int(input("Cek angka genap atau ganjil: "))
if moduled_number % 2 == 0:
    print("Angka anda genap")
else:
    print("Angka anda ganjil")

    # 18) Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
floored_number = 7 // 3
int_conv_value = int(2.7)
comparing_value_18 = floored_number == int_conv_value
if comparing_value_18 == True:
    print('Ya itu sama')
else:
    print('Tidak itu tidak sama')

    # 19) Check if type of '10' is equal to type of 10
check_str = type('10')
check_int = type(10)
comparing_str_int = check_int == check_str
if comparing_str_int == True: 
    print('Ya tipenya sama')
else: 
    print('Tidak tipenya beda')

    # 20) Check if int('9.8') is equal to 10
if int(float('9.8')) == 10:
    print("True")
else:
    print('False') # Bcs 9 != 10

    # 21) Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
# Example:
# Enter hours: 40
# Enter rate per hour: 28
# Your weekly earning is 1120

jam_kerja = int(input("Masukkan jam kerja per hari: "))
gaji_per_jam = int(input('Masukkan rata-rata gaji per jam: '))
pendapatan_mingguan = jam_kerja * 7 * gaji_per_jam
print("\nJam kerja harian mu adalah:",  jam_kerja, 
      "\nGaji per jam mu adalah:", gaji_per_jam, 
      "\nPendapatan mingguan mu adalah:", pendapatan_mingguan)

    # 22) Write a script that prompts the user to enter number of years. Calculate the number of seconds a person can live. Assume a person can live hundred years
# Example:
# Enter number of years you have lived: 100
# You have lived for 3153600000 seconds.

tahun_hidup = int(input('Masukkan lama hidup mu dalam tahun: '))
lama_detik = tahun_hidup * 365 * 24 * 3600
print('\n Tahun hidupmu:', tahun_hidup,
      "\n Kamu telah hidup selama:", lama_detik,  'detik')

print()

    # 23) Write a Python script that displays the following table
# 1 1 1 1 1
# 2 1 2 4 8
# 3 1 3 9 27
# 4 1 4 16 64
# 5 1 5 25 125

# identifikasi kasus
# baris: kiri <> kanan
# kolom: atas <> bawah

# baris 1: n, 
# baris 2: baris 1/ n,
# baris 3: baris 2* n,
# baris 4: baris 3 * n,
# baris 5: baris 4 * na,

# kolom selalu bertambah n + 1


for n_pertama in range(1, 6): # Nilai yang diambil (1, 2, 3, 4, ,5)
    baris_1 = n_pertama
    baris_2 = int(baris_1 / n_pertama)
    baris_3 = int(baris_2 * n_pertama)
    baris_4 = int(baris_3 * n_pertama)
    baris_5 = int(baris_4 * n_pertama) 

    hasil = (baris_1, baris_2, baris_3, baris_4, baris_5)
    print(hasil)

    # GYATT 🔥🔥

# FINISHED