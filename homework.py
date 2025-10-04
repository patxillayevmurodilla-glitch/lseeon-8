# # homework 1
#
# def foydalanuvchi_malumotlari(name, age, current_year=2025):
#     birth_year = current_year - age
#     print(f"{name} {age} yoshda, tug‘ilgan yili {birth_year}")
#
# foydalanuvchi_malumotlari("Shohruh", 22)


# # homework 2

# def kvadrat_kub(son):
#     print(f"Kvadrati: {son ** 2}")
#     print(f"Kubi: {son ** 3}")
#
# kvadrat_kub(5)

# # homework 3

# def juftmi_toqmi(son):
#     if son % 2 == 0:
#         print("Juft son")
#     else:
#         print("Toq son")
#
# juftmi_toqmi(8)


# # homework 4

# def taqqoslash(son_1, son_2):
#     if son_1 > son_2:
#         print(f"{son_1} > {son_2}")
#     elif son_1 < son_2:
#         print(f"{son_1} < {son_2}")
#     else:
#         print(f"{son_1} = {son_2}")
#
# taqqoslash(4,4)

# # homework 5

def yosh_aniqlash(ism, familiya, tugilgan_yil, hozirgi_yil=2025):
    yosh = hozirgi_yil - tugilgan_yil
    print(f"{ism} {familiya} {yosh} yoshda")

yosh_aniqlash("Murodilla", "Patxullayev", 2011)