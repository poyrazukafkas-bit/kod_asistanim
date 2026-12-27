'Soru : Kullanıcıdan doğum yılı girilmesi istenmektedir. Yaşı 18 den küçükler için Ekrana .... yaşındasınız Reşit Değilsiniz yazacaktır.'''

dogumyili=int(input("DOĞUM YILINIZI GİRİNİZ : "))
yas=2026-dogumyili
if (yas<18) :
    print(f"{yas} yaşındasınız Reşit DEĞİLSİNİZ!",)
else:
     print(f"{yas} yaşındasınız Reşitsiniz!",)
print("programdan çıkıyoruz.")
