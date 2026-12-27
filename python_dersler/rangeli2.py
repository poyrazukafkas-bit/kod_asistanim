#kullanıcı tarafından başlangıç ve bitiş değerleri girilen sayılar arasındaki tüm sayıları ekranayazdıran program
baslangic=int(input("Başlangıç değerini gir : "))
bitis=int(input("Bitiş değerini gir : "))
for sayi in range(baslangic,bitis+1,1):
    print(sayi)
