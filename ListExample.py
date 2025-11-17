print("Hello, World!")
nama = input("Masukkan nama kamu: ")
print("Halo,", nama)
umur = 18

if umur >= 17:
    print("Kamu sudah cukup umur.")
else:
    print("Kamu belum cukup umur.")
for i in range(5):
    print("Perulangan ke-", i)
angka = 1
while angka <= 5:
    print(angka)
    angka += 1
def tambah(a, b):
    return a + b

print(tambah(5, 3))
buah = ["apel", "mangga", "jeruk"]

buah.append("pisang")
print(buah[0])      # akses elemen pertama
print(len(buah))   # jumlah elemen
orang = {
    "nama": "Budi",
    "umur": 20
}

print(orang["nama"])
try:
    x = int("abc")
except ValueError:
    print("Terjadi error: input bukan angka")
class Mobil:
    def __init__(self, merk, warna):
        self.merk = merk
        self.warna = warna

    def info(self):
        print(f"Mobil {self.merk} berwarna {self.warna}")

m = Mobil("Toyota", "Hitam")
m.info()
