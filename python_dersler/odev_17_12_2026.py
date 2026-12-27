print("=== Kod-Asistan Sistemine Hoşgeldiniz===")
kullanici_adi=input("Lütfen adınızı girinz: ")
print(f"Merhaba {kullanici_adi}. Giriş başarılı. Lütfen yapmak istediğiniz işlemi seçiniz:\n")

# Menü Standarların Sunulması

print("1-Siber Güvenlik ve Kimlik Doğrulama Testi")
print("2-Kararlı Vucüt Kitle İndeksi Hesaplayıcı")
print("3-Sistem Sürüm N,lgisi ve Çıkış")

secim=input("?\nSeçiminiz[1/2/3): ")
if secim=="1":
    print("\n[SİBER GÜVENLİK MODÜLÜ AKTİF]")
    Kullanici_turu==input("Kullanıcı türünüzü giriniz(Yönetici/Misafir):")
    if kullanıcı_turu=="Yönetici":
        print("Tam yetki sağlandı. Tüm Kaynak kodlar erişime açık.")
    elif kullanıcı_turu=="Misafir":
        print("Kısıklı yetki sağlandı. Sadece okuma modundasınız.")
    else:
        print("Tanımsız Rol!Güvenlik Protokölü Devreye Girdi!")

elif secim=="2":
    print("\n[VUCUT KİTLE İNDEKSİ HESAPLAYICI AKTİF]")
    kilo=float(input("Kilonuzu giriniz(kg):"))
    boy=float(input("Boyunuzu giriniz(Örn:1.75):"))
    vki=kilo/(boy**2)
    
  #f-string ile biçimlendirilmiş çıktı
    
print(f"\nHesaplanan İndeks Değeriniz:{vki:2f}")

  #VKİ Sonucun u Çok Kriterli Değerlendirme
if vki<18.5:
    print("Durum:Standartların Değerlendirmenin Altındasınız")
    
elif 18.5<vki<25:
    print("Durum:Tebrikler,standart değerdesiniz.")
    
else:
    print("Durum:Standart Derğerlerin Üzerindesiniz")
    
if secim=="3":
    print(f"\nSistemden çıkılıyor... Güvemli günler dileriz{kullanıcı_adi}.")
    print("Mevcut Proje Deposu:GitHub v.03 - Kararlı Sürüm.")
    
else:
    print("\nHatalı Seçim! Lütfen menüde belirtilen rakamlardan (1,2 veya 3) birini giriniz")
    
                     
