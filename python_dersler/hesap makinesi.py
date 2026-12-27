#input()fonksiyonu kullanıcının veri girişi apmasını sağlar.
sayi1= int(input("Birinci Sayıyı giriniz: "))
print(sayi1)
print("sayının veri türü: " , type(sayi1))
# input fonksiyonu ile alınan veriler,(string) veri türü olarak alınır.
#matematiksel işlem yapılacak ise
#alınan değer int ,float gibi sayısal veri türlerine dönüştürülür
sayi2= int(input("İkinci Sayıyı giriniz : "))
print(sayi2)
print("sayının veri türü : " , type(sayi2))
sonuc=sayi1+sayi2
print(" Toplama işleminin sonucu : " ,sonuc)
print("sonucun veri türü: " , type(sonuc))
