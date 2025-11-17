orang = {
    "nama": "Budi",
    "umur": 20,
    "kota": "Jakarta"
}
print(orang)
orang = {"nama": "Siti", "umur": 22}
print(orang["nama"])   # Siti
print(orang["umur"])   # 22
orang = {"nama": "Andi", "umur": 25}
orang["umur"] = 26
print(orang)
mobil = {"merk": "Toyota"}
mobil["warna"] = "Hitam"

print(mobil)
buah = {"apel": 10, "mangga": 5, "jeruk": 7}

del buah["mangga"]        # hapus key tertentu
print(buah)

buah.pop("apel")          # hapus dan kembalikan nilainya
print(buah)
data = {"a": 1, "b": 2}

print("a" in data)   # True
print("c" in data)   # False
orang = {"nama": "Rina", "umur": 30}

for key in orang:
    print(key)
for value in orang.values():
    print(value)
for key, value in orang.items():
    print(key, ":", value)
siswa = {
    "001": {"nama": "Ani", "nilai": 85},
    "002": {"nama": "Budi", "nilai": 90}
}

print(siswa["002"]["nama"])   # Budi
orang = {"nama": "Dewi"}

print(orang.get("umur", "Data tidak ada"))
data = {"a": 1, "b": 2}
data.clear()

print(data)   # {}
