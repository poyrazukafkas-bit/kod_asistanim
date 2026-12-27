# SİBER GÜVENLİK KATMANI:İKİ AŞAMALI YETKİLENDİRME PROTOKOLÜ
sistem_parolasi="Fatih1453"
dogrulama_kodu=5532
girilen_parola=input("Sistem parolasını giriniz:")
if girilen_parola==sistem_parolasi:
    print("1.Aşama Başarılı: Parola doğruandı")
    girilen_kod=int(input("Telefonunuza gelen 4 haneli doğrulama kodunu giriniz:"))
    if girilen_kod==dogrulama_kodu:
        print("2.Aşama Başarılı: Kimlik Doğrulandı: Giriş Yapıldı")
    else:
         print("Doğrulama Kodu Hatalı: Erişim engellendi")
else:
    print("Erişim Hatalı: Hatalı Sistem Parolası")
            
