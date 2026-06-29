import random
import string
print("Şifre türü seçin:")
print("1 - Sadece rakam")
print("2 - Sadece harf")
print("3 - Karışık")

tur = input("Seçiminiz: ")
if tur == "1":
    havuz = string.digits
elif tur == "2":
    havuz = string.ascii_letters
elif tur == "3":
    havuz = string.digits + string.ascii_letters
else:
    print("Geçersiz seçim!")

uzunluk = int(input("Şifre uzunluğu: "))

print("\nİşte seçenekleriniz:")
for i in range(5):
    sifre = "".join(random.choices(havuz, k=uzunluk))
    print(f"{i+1} - {sifre}")
    sifreler = []
for i in range(5):
    sifre = "".join(random.choices(havuz, k=uzunluk))
    sifreler.append(sifre)
    print(f"{i+1} - {sifre}")
    secim = int(input("Hangi şifreyi seçiyorsunuz? (1-5): "))
print(f"Seçtiğiniz şifre: {sifreler[secim-1]}")