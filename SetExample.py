buah = {"apel", "mangga", "jeruk"}
print(buah)
angka = {1, 2, 2, 3, 4, 4}
print(angka)   # hasilnya {1, 2, 3, 4}
warna = {"merah", "biru"}
warna.add("hijau")
print(warna)
angka = {1, 2}
angka.update([3, 4, 5])
print(angka)
buah = {"apel", "jeruk", "mangga"}

buah.remove("jeruk")  # error jika tidak ada elemen
print(buah)

buah.discard("anggur")  # tidak error jika elemen tidak ada
print(buah)
angka = {10, 20, 30}
item = angka.pop()
print("Elemen terambil:", item)
print("Sisa set:", angka)
hewan = {"kucing", "anjing", "burung"}

print("kucing" in hewan)   # True
print("sapi" in hewan)     # False
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)            # {1, 2, 3, 4, 5}
print(a.union(b))
a = {1, 2, 3}
b = {2, 3, 4}

print(a & b)               # {2, 3}
print(a.intersection(b))
a = {1, 2, 3, 4}
b = {3, 4}

print(a - b)                  # {1, 2}
print(a.difference(b))
a = {1, 2, 3}
b = {3, 4, 5}

print(a ^ b)                     # {1, 2, 4, 5}
print(a.symmetric_difference(b))
