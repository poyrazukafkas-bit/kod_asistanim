""" SORU : Kullanıcıdan istenilen kilo ve boy bilgisi ile vücut kitle endeksi hesapanarak, ekrana yazdırılacaktır"""
kilo=float(input("Kilo bilginizi giriniz : "))
boy=float(input("Boy bilginizi girniz : "))
vki=kilo/boy**2 # vki=kilo/boy*boy
print("HESAPLANAN VÜCUT KİTLE İNDEKSİNİZ : ",vki)
