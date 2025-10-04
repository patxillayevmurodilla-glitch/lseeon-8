# def salom_ber() :
#     print("Salom Murodilla")
# salom_ber()

#
# def kopaytir(a,b):
#     print(a * b)
# kopaytir(6,8)
#
# def bol(a,b):
#     print(a / b)
# bol(15,5)
#
#
#
# def kopaytir(a,b):
#     return a * b
# print(kopaytir(6,8))
#
#
# def bol(a,b):
#     return a / b
# print(bol(15,5))
#


suma = 0

def kopaytir(a, c ,b):
    if c == '':
        return a+b
        return a-b
        return a/b
        return a*b

a = int(input("Son kiriting: "))
c = input("qiymat kiriting: ")
b = int(input("Son kiriting: "))


print(kopaytir())


#
# def user(name, birthday_year, current_year=2025):
#     age = int(current_year) - int(birthday_year)
#     print(f"Ism: {name}, Yoshi: {age} yosh, Tug‘ilgan yili: {birthday_year}, Hozirgi yil: {current_year}")
#
# name = input("Ismingizni kiriting: ")
# birthday_year = input("Tug‘ilgan yilingizni kiriting: ")
# current_year = input("Hozirgi yilni kiriting (yoki bo‘sh qoldiring): ")
#
# if current_year == "":
#     user(name, birthday_year)
# else:
#     user(name, birthday_year, current_year)