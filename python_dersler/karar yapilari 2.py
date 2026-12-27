sepettutari=float(input("Sepet Tutarını Giriniz : "))
yas=int(input(" Müşteri yaşını giriniz :"))
# Kupon aktifliğini Kasiyer Y/N şeklinde girecek
kuponaktif=input(" Kupon Aktif mi? Y/N : ")
if kuponaktif=="Y" :
    kupondurum=True
else:
    kupondurum=False
if((kupondurum==True and yas>=18)or sepettutari>=500):
    indirim_tutari=sepet_tutari*0.10
    son_tutar=sepettutari-indirim_tutari
    
    
