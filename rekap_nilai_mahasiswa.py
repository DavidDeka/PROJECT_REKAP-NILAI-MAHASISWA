# Menyimpan seluruh data mahasiswa
data_mahasiswa = []

def nilai_mahasiswa(data_mahasiswa):
    while True:
        nama = input("Masukkan nama mahasiswa: ").strip()
        if nama == "":
            print("Nama tidak boleh kosong! Silakan input ulang.")
        else:
            break
    
    while True:
        nilai_input = input("Masukkan nilai mahasiswa: ").strip()
        if nilai_input == "":
            print("Nilai tidak boleh kosong!")
            continue
        try:
            nilai = float(nilai_input)
            if nilai < 0 or nilai > 100:
                print("Nilai harus antara 0 sampai 100!")
                continue
            break

        except ValueError:
            print("Input nilai harus berupa angka!")

#untuk while/perulangan di atas menggunakan AI

    mahasiswa = {"nama": nama, "nilai": nilai}
    data_mahasiswa.append(mahasiswa)
    print("Data mahasiswa berhasil ditambahkan!")
    return data_mahasiswa

def penentuan_grade(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    else:
        return "D"

def hitung_rata_rata(rata_rata):
    if len(rata_rata) == 0:
        return 0

    return sum(rata_rata) / len(rata_rata)

def semua_data(semua):
    if len(semua) == 0:
        print("Belum ada data mahasiswa!")
        return
    print("\n========== DATA MAHASISWA ==========")
    for mahasiswa in semua:
        nama = mahasiswa["nama"]
        nilai = mahasiswa["nilai"]
        grade = penentuan_grade(nilai)
        print(f"Nama  : {nama}")
        print(f"Nilai : {nilai}")
        print(f"Grade : {grade}")
        print("-----------------------------------")

def penentuan_ranking(ranking):
    if len(ranking) == 0:
        print("Belum ada data mahasiswa!")
        return
    ranking = sorted(
        ranking,
        key=lambda mahasiswa: mahasiswa["nilai"],
        reverse=True
    )
    print("\n========== RANKING MAHASISWA ==========")
    for urutan, mahasiswa in enumerate(ranking, start=1):
        print(
            f"{urutan}. {mahasiswa['nama']} - "
            f"Nilai: {mahasiswa['nilai']}"
        )

def hasil_kelulusan(hasil):
    if len(hasil) == 0:
        print("Belum ada data mahasiswa!")
        return
    print("\n========== HASIL KELULUSAN ==========")
    for mahasiswa in hasil:
        if mahasiswa["nilai"] >= 75:
            status = "LULUS"
        else:
            status = "TIDAK LULUS"
        print(f"{mahasiswa['nama']} : {status}")

def simpan_data(save):
    if len(save) == 0:
        print("Tidak ada data yang dapat disimpan!")
        return
    with open("data_mahasiswa.txt", "w", encoding="utf-8") as file:
        for mahasiswa in save:
            file.write(
                f"{mahasiswa['nama']}|{mahasiswa['nilai']}\n"
            )
    print("Data berhasil disimpan ke file TXT!")

def baca_data(cek):
    try:
        with open("data_mahasiswa.txt", "r", encoding="utf-8") as file:
            cek.clear()
            for baris in file:
                nama, nilai = baris.strip().split("|")

                mahasiswa = {
                    "nama": nama,
                    "nilai": float(nilai)
                }
                cek.append(mahasiswa)
        if len(cek) == 0:
            print("File tidak memiliki data!")
        else:
            print("Data berhasil dibaca!")
    except FileNotFoundError:
        print("File data_mahasiswa.txt belum tersedia!")

def menu_utama(data_mahasiswa):
    while True:
        print("\n================================")
        print("     REKAP NILAI MAHASISWA")
        print("================================")
        print("1. Input Data Mahasiswa")
        print("2. Tampilkan Data")
        print("3. Hitung Rata-rata Nilai")
        print("4. Tampilkan Ranking")
        print("5. Hasil Kelulusan")
        print("6. Simpan Data")
        print("7. Baca Data")
        print("8. Keluar")
        print("================================")

        pilihan = input("Pilih menu (1-8): ")
        if pilihan == "1":
            while True:
                berhasil=nilai_mahasiswa(data_mahasiswa)
                if not berhasil:
                    break
                pilihan = input("Tambah mahasiswa lagi? (y/n): ").lower()
                if pilihan == "n":
                    break
        elif pilihan == "2":
            semua_data(data_mahasiswa)

        elif pilihan == "3":
            nilai = [mahasiswa["nilai"] for mahasiswa in data_mahasiswa]
            rata_rata = hitung_rata_rata(nilai)
            print(f"Rata-rata nilai mahasiswa: {rata_rata:.2f}")

        elif pilihan == "4":
            penentuan_ranking(data_mahasiswa)

        elif pilihan == "5":
            hasil_kelulusan(data_mahasiswa)

        elif pilihan == "6":
            simpan_data(data_mahasiswa)

        elif pilihan == "7":
            baca_data(data_mahasiswa)

        elif pilihan == "8":
            print("Terima kasih telah menggunakan program!")
            break

        else:
            print("Pilihan tidak valid! Silakan coba lagi.")

# Menjalankan program
if __name__ == "__main__":
    menu_utama(data_mahasiswa)