# cetak angka 0 sampai 4
for i in range(5):
    print(i)
buah = ["apel", "pisang", "jeruk"]
for b in buah:
    print("Saya suka", b)
for idx, nilai in enumerate(buah, start=1):
    print(idx, nilai)
d = {"nama": "Ari", "umur": 25}
for k, v in d.items():
    print(k, "=>", v)
n = 3
while n > 0:
    print("n =", n)
    n -= 1
for x in range(1, 6):
    if x == 3:
        continue   # lewati 3
    if x == 5:
        break      # hentikan loop saat x == 5
    print(x)
matrix = [[1,2], [3,4]]
for row in matrix:
    for val in row:
        print(val)
# kuadrat 0..4
squares = [i*i for i in range(5)]
print(squares)  # [0,1,4,9,16]
names = ["Ani", "Budi"]
scores = [90, 85]
for n, s in zip(names, scores):
    print(n, "->", s)
for i in range(3):
    print(i)
else:
    print("Selesai tanpa break")
