rol=input("Rolünüzü Giriniz:").lower()
if rol=="yonetici":
    print("Erişime İzin Verildi.")
elif rol=="personel":
    derece=int(input("Güvenlik Derecesini Giriniz:"))

    if derece >=3:
        print("Erişim izni verildi. Laboratuvar alanına geçebilirsiniz.")
    else:print("Erişim engellendi. Yetersiz güvenlik derecesi!")
else:print("Hatalı Rol Tanımlaması")

