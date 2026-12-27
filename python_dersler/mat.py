Sayi1=float(input("1.Sayıyı Giriniz:"))
Sayi2=float(input("2.Sayıyı Giriniz:"))
islem=input("İşlem Giriniz:(+,-,*,/)")
if islem=="+":
    print(Sayi1+Sayi2)
elif islem=="-":
    print(Sayi1-Sayi2)
elif islem=="*":
    print(Sayi1*Sayi2)
elif islem=="/":
    print(Sayi1/Sayi2)
else:
    print("Geçersiz İşlem")
