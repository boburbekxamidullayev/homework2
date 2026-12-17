son = int(input("1 Xonadan yoki 5 Xonagacha bo'lsin [!]\n Son Kiriting: "))

first = None
second= None
third = None
fourth = None
fifth = None


first = son % 10
son = son // 10
if son % 10 > 0:
   second = son % 10
son = son // 10
if son % 10 > 0:
   third = son % 10
son = son // 10
if son % 10 > 0:
   fourth = son % 10
son = son // 10
if son % 10 > 0:
   fifth = son % 10



sonlar = [fifth, fourth, third, second, first]
i = 0
while i <  len(sonlar):
   if sonlar[i] != None:
    print(sonlar[i], end=" ") 
   i+=1
 