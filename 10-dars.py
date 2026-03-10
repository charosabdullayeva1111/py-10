# #22.11.24
# #mavzu:
# Ikki xonali sonni, matn ko'rinishida chiqaruvchi kod


n = int(input("n="))
birlik = n % 10 #2
onlik = n // 10 #1
natija = ""
if onlik == 1:
    natija = natija + "o'n"
if onlik == 2:
    natija = natija + "yigirma"
if onlik == 3:
    natija = natija + "o'ttiz"    
    
if birlik == 1:
     natija = natija + " bir"
if birlik == 2:
     natija = natija + " ikki"
if birlik == 3:
     natija = natija + " uch"
if birlik == 4:
     natija = natija + " to'rt"
if birlik == 5:
     natija = natija + " besh"
if birlik == 6:
     natija = natija + " olti"
if birlik == 7:
     natija = natija + " yetti" 
if birlik == 8:
     natija = natija + " sakkiz"
if birlik == 9:
     natija = natija + " to'qqiz"    
    
print(natija)






# #Topshiriq: berilgan sonni matn ko'rinishiga o'tkazish(Universal)
#nuqtadan keyn tin qo'shimchasi qo'shilishi
# natija = []
# xona = 0
# n = int(input("n = "))
# sozlar=["bir","ikki","uch","to'rt","besh","olti","yetti","sakkiz","to'qqiz",
#         "o'n","yigirma","o'ttiz","qirq","ellik","oltmish","yetmish","sakson","to'qson",
#         "yuz", "ming", "million","milliard","trilion","trilliard","quintillion", "septillion",
#         "octalion"]
# unlik = -1
# minglik = 1
# a = 0
# while n > 0:
#     xona += 1#3
#     son = n % 10#8
#     if xona == 1:
#         natija.append(sozlar[son-1])
#     elif xona == unlik+3:
#         natija.append(sozlar[son+8]) 
#         unlik+=3
#     elif xona % 3 == 0:
#         natija.append(sozlar[son-1] + " " + sozlar[18]) #yuz
#     elif xona == minglik + 3:
#         natija.append(sozlar[son-1] + " " + sozlar[19 + a])
#         a+=1
#         minglik+=3
#     n = n // 10
# natija.reverse()

# javob = " ".join(natija)
# print(javob)