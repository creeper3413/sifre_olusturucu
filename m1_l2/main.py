import random
sifre = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
girilen = int(input("Kaç karakterli şifre istiyorsunuz: "))
sakla = ""
for i in range(girilen):
    sakla += random.choice(sifre)
print("Şifreniz:", sakla)