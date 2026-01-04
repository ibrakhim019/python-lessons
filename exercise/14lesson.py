# -*- coding: utf-8 -*-
"""
Created on Sun Jan  4 04:11:01 2026

@author: Ibrahim
"""

# car_0 = {'model':'ferrari', 'rang':'qizil'}
# print(car_0['model'])


# talaba_0 = {'ism':'murod alimov', 'yosh':20, 't_yil':2000}
# print(f"{talaba_0['ism'].title()}, \
#     {talaba_0['t_yil']}-yilda tug'ilgan, \
#         {talaba_0['yosh']} yoshda")
        
# talaba_0['kurs'] = 4 # yangi, 'kurs' nomli kalit so'zga 4 qiymatini yuklaymiz    
# talaba_0['fakultet'] = 'informatika' # 'fakultet' ga esa 'informatika' 
# print(talaba_0)


#bo'sh lug'at
# talaba_1 = {}
# talaba_1['ism'] = 'ibrahim toichiyev'
# talaba_1['kurs'] = 3
# talaba_1['yosh'] = 23
# print(talaba_1)
# print(f"Talaba {talaba_1['ism'].title()} {talaba_1['kurs']} -kurs")

# talaba_0 = {'ism':'murob olimov', 'yosh':20, 't_yil':2000}
# print(talaba_0)
# del talaba_0['yosh'] #yosh degan kalit so'z va qiymatni o'chiramiz
# print(talaba_0)

# telefonlar = {
#     'ali':'iphone x',
#     'vali':'galaxy s9',
#     'olim':'mi 10 pro',
#     'orif':'nokia 3310'
#     }


# # # phone = telefonlar['hasan']
# # # print(f"Hasanning telefoni{phone}")

# phone = telefonlar.get('hasan','Bunday ism mavjud emas')
# print(phone)

# phone = telefonlar.get('hasan')
# print(phone)


# family = {}
# family['otam'] = 'Ziyovuddin'
# family['otam_t_yil'] = 1978
# family['otam_shahri'] = 'Aqqola'
# family['onam'] = 'Muborak'
# family['onam_t_yil'] = 1981
# family['onam_shahar'] = 'aksukent'
# family['ukam'] = 'muhammad'
# family['ukam_t_yil'] = 2003
# family['ukam_shahar'] = 'aksukent'
# print(family)
# print(f"Otamning ismi {otam}, \
#       {otam_t_yil}-yilda, \
#           {otam_shahar} viloyatida tug'ilgan")


otam = {'ismi':'ziyovuddin', 't_yil':1978, 'shahar': 'oqqala' }
onam = {'ismi':'muborak', 't_yil':1981, 'shahar': 'aqsukent' }
ukam =  {'ismi':'muhammad', 't_yil':2003, 'shahar': 'aqsukent' }
print(f"Otamning ismi {otam['ismi'].title()}, \
      {otam['t_yil']}-yilda, \
          {otam['shahar'].title()} viloyatida tug'ilgan.")

print(f"Onamning ismi {onam['ismi'].title()}, \
      {onam['t_yil']}-yilda, \
          {onam['shahar'].title()} viloyatida tug'ilgan.")

print(f"Ukamning ismi {ukam['ismi'].title()}, \
      {ukam['t_yil']}-yilda, \
          {ukam['shahar'].title()} viloyatida tug'ilgan.")
          
f_meals = {'otam':'osh', 'onam':'manti', 'ukam':'shorva'}    
print(f"Otamning sevimli taomi {f_meals['otam']}, \
      Onamning sevimli taomi {f_meals['onam']}, \
          Ukamning sevimli taomi {f_meals['ukam']}")    
          
python = {'integer':'butun son', 'float':'onlik son', 'string':'matn', 'if':'shart', 'else':'bo\'masam',
          'sort':'tartiblash', 'title':'soz boshidagi harfni katta qilish', 'del':'o\'chirib tashash','list':'ro\'yhat', 'tuple':'o\'zgarmas ro\'yhat'}
print(python)

words = input("So'z kiriting: ")
# words = python.get(words, 'Bunday so\'z mavjud emas')
# print(words)

# n = python.get(words)
# if n ==None:
#         print("Bunday so\'z mavjud emas")
# else:
#         print(f"{words.title()} so'zi {n} deb tarjima qilinadi")

