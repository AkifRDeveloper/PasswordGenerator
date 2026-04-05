import random
karakter = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
sifre_rakam = int(input('Ne kadar uzun bir parola istiyorsunuz?'))
parola = ''
for i in range(sifre_rakam):
    parola += random.choice(karakter)
print(parola)
