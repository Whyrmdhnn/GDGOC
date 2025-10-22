
nama = input("Masukkan nama kamu: ")
ulang = int(input("Ingin menampilkan berapa kali nama kamu? "))


print("\n--- Hasil Perulangan ---")
for i in range(ulang):
    print(f"{i+1}. Halo {nama}!")

print("\nSelesai menampilkan sebanyak", ulang, "kali.")
