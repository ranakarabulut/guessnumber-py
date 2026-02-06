print("Sayiyi tahmin et")

number = 15
guess = int(input("Tahmini gir: "))

while guess != number:
    if guess < number:
        print("Daha büyük bir sayi deneee.")
        guess = int(input("Yeni tahminini gir: "))
    elif guess > number:
        print("Daha küçük bir sayi deneeee.")
        guess = int(input("Tekrar bir tahmin gir: "))
else: 
    print("doğru tahmin!")
