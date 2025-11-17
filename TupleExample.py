buah = ("apel", "mangga", "jeruk")
print(buah)
buah = ("apel", "mangga", "jeruk")
print(buah[0])  # apel
print(buah[2])  # jeruk
angka = (1, 2, 3)
angka[0] = 5   # akan error karena tuple tidak bisa diubah
data = ("Budi", 20, True, 55.3)
print(data)
nested = (1, 2, (3, 4, 5))
print(nested[2][1])  # 4
person = ("Andi", 25, "Jakarta")

nama, umur, kota = person

print(nama)   # Andi
print(umur)   # 25
print(kota)   # Jakarta
a = (1, 2, 3)
b = (4, 5)

c = a + b
print(c)
angka = (1, 2)
result = angka * 3

print(result)   # (1, 2, 1, 2, 1, 2)
warna = ("merah", "biru", "hijau")

print("biru" in warna)      # True
print("kuning" in warna)    # False
satu = (5,)
print(type(satu))  # <class 'tuple'>
