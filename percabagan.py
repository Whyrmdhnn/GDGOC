nama = input("Masukkan nama kamu: ")
umur = int(input("Masukkan umur kamu: "))

if umur < 13:
    kategori = "Anak-anak"
elif umur < 18:
    kategori = "Remaja"
elif umur < 60:
    kategori = "Dewasa"
else:
    kategori = "Lansia"

print(f"\nHalo {nama}, kamu termasuk kategori {kategori}.")
