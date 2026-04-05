import random
karakter = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
sifre_rakam = int(input('How long of a password do you want? (Write a number)'))
parola = ''
for i in range(sifre_rakam):
    parola += random.choice(karakter)
print(parola)
