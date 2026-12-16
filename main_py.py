
while True:
    print("==============================")
    print("      EXPENSE TRACKER")
    print("==============================")
    print("1. Tambah Pengeluaran")
    print("2. Lihat Pengeluaran")
    print("3. Lihat Total Pengeluaran")
    print("4. Hapus Pengeluaran")
    print("5. Simpan Data")
    print("6. Keluar")
    print("==============================")

    pilihan = input("Pilih menu (1-6): ")

    if pilihan == "1":
        print("Kamu memilih Tambah Pengeluaran")

    elif pilihan == "2":
        print("Kamu memilih Lihat Pengeluaran")

    elif pilihan == "3":
        print("Kamu memilih Lihat Total Pengeluaran")

    elif pilihan == "4":
        print("Kamu memilih Hapus Pengeluaran")

    elif pilihan == "5":
        print("Kamu memilih Simpan Data")

    elif pilihan == "6":
        print("Program ditutup")
        break

    else:
        print("Pilihan tidak valid!")

    print()

angka = 1

while angka <= 5:
    print(angka)
    angka = angka + 1
