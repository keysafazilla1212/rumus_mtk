print("=== Luas Bangun Datar ===")
print("1. Persegi")
print("2. Persegi Panjang")
print("3. Segitiga")
print("4. Lingkaran")

pilihan = int(input("Pilih Bangun Datar: "))

if pilihan == 1:
    sisi = float(input("Masukkan sisi: "))
    luas = sisi * sisi
    print("Luas persegi =", luas)

elif pilihan == 2:
    panjang = float(input("Masukkan panjang: "))
    lebar = float(input("Masukkan lebar: "))
    luas = panjang * lebar
    print("Luas persegi panjang =", luas)

elif pilihan == 3: 
    alas = float(input("Masukkan alas: "))
    tinggi = float(input("Masukkan tinggi: "))
    luas = 0.5 * alas * tinggi
    print("Luas segitiga =", luas)

elif pilihan == 4: 
    import math
    jari_jari = float(input("Masukkan jari-jari: "))
    luas = math.pi * jari_jari ** 2
    print("Luas lingkaran =", luas)

else:
    print("Pilihan tiadak tersedia")