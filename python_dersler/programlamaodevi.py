yazili1=float(input("1.yazılı notunu gir:"))
yazili2=float(input("2.yazılı notunu gir:"))
performans1=float(input("1. performans notunu gir:"))
performans2=float(input("2. performans notunu gir:"))

ortalama=(yazili1+yazili2+performans1+performans2)/4

print("Ortalaman:",ortalama)

if ortalama >=50:
    print("Geçti")
else:
    print("Kaldı")
