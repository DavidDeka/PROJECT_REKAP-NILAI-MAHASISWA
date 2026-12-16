# Data mahasiswa disimpan menggunakan list dan dictionary
data_mahasiswa_list = []

# fungsi 1 (tambah_mahasiswa) untuk input nama dan nilai
def data_mahasiswa(data):
    nama = input("Masukkan nama mahasiswa: ").strip()
    if nama == "":
        print("Nama tidak boleh kosong!")
        return data
    try:
        nilai = float(input("Masukkan nilai mahasiswa: "))
        if nilai < 0 or nilai > 100:
            print("Nilai harus antara 0 sampai 100!")
            return data
    except ValueError:
        print("Input nilai harus berupa angka!")
        return data
    mahasiswa = {
        "nama": nama,
        "nilai": nilai
    }
    data.append(mahasiswa)
    print("Data mahasiswa berhasil ditambahkan!")
    return data

# fungsi 2 (tentukan_grade) untuk menentukan grade nilai
def menentukan_grade(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    else:
        return "D"

# fungsi 3 (hitung_rata_rata) untuk mencari rata rata 
def hitung_rata_rata(rata_rata):
    if len(rata_rata) == 0:
        return 0
    total = 0
    for mahasiswa in rata_rata:
        total += mahasiswa["nilai"]
    rata_rata = total / len(rata_rata)
    return rata_rata


# fungsi 4 (tampilkan_data) untuk outputnya
def semua_data(data):
    if len(data) == 0:
        print("Belum ada data mahasiswa!")
        return
    print("\n===== DAFTAR NILAI MAHASISWA =====")
    for mahasiswa in data:
        grade = menentukan_grade(mahasiswa["nilai"])
        print("Nama  :", mahasiswa["nama"])
        print("Nilai :", mahasiswa["nilai"])
        print("Grade :", grade)
        print("----------------------------")

# fungsi 5 (tampilkan_ranking) mengurutkan nilai teratas
def penentuan_ranking(data):
    if len(data) == 0:
        print("Belum ada data untuk ranking!")
        return
    ranking = sorted(
        data,
        key=lambda mahasiswa: mahasiswa["nilai"],
        reverse=True
    )
    print("\n===== RANKING MAHASISWA =====")
    for nomor, mahasiswa in enumerate(ranking, start=1):
        print(
            nomor,
            mahasiswa["nama"],
            "-",
            mahasiswa["nilai"]
        )

# fungsi 6 (tampilkan_kelulusan) untuk menentukan status mahasiswa
def hasil_kelulusan(peringkat):
    if len(peringkat) == 0:
        print("Belum ada data mahasiswa!")
        return
    print("\n===== STATUS KELULUSAN =====")
    for mahasiswa in peringkat:
        if mahasiswa["nilai"] >= 75:
            status = "LULUS"
        else:
            status = "TIDAK LULUS"
        print(mahasiswa["nama"], ":", status)

# fungsi 7 (simpan data) menyimpan data ke file .txt
def simpan_data(data):
    try:
        with open("data_mahasiswa.txt", "w") as file:
            for mahasiswa in data:
                file.write(
                    f"{mahasiswa['nama']},{mahasiswa['nilai']}\n"
                )
        print("Data berhasil disimpan!")
    except OSError:
        print("Gagal menyimpan data!")

def baca_data():
    data = []
    try:
        with open("data_mahasiswa.txt", "r") as file:
            for baris in file:
                nama, nilai = baris.strip().split(",", 1)
                data.append({
                    "nama": nama,
                    "nilai": float(nilai)
                })
        print("Data berhasil dibaca!")
    except FileNotFoundError:
        print("File data_mahasiswa.txt belum ada!")
    except (OSError, ValueError):
        print("Gagal membaca data!")
    return data

#perulangan utnuk memasukan data mahasiswa
# while True:
#     data_mahasiswa_list = data_mahasiswa(data_mahasiswa_list)
#     pilihan = input("Tambah mahasiswa lagi? (y/n): ").lower()
#     if pilihan == "n":
#         break

# memanggil fungsi untuk dijalankan
def menu_utama():
    global data_mahasiswa_list

    while True:
        print("\n================================")
        print("     REKAP NILAI MAHASISWA")
        print("================================")
        print("1. Input Data Mahasiswa")
        print("2. Tampilkan Semua Data")
        print("3. Hitung Rata-rata Nilai")
        print("4. Tampilkan Ranking")
        print("5. Hasil Kelulusan")
        print("6. Simpan Data")
        print("7. Baca Data")
        print("8. Keluar")
        print("================================")

        pilihan = input("Pilih menu (1-8): ")

        if pilihan == "1":
            data_mahasiswa(data_mahasiswa_list)

        elif pilihan == "2":
            semua_data(data_mahasiswa_list)

        elif pilihan == "3":
            rata_rata = hitung_rata_rata(data_mahasiswa_list)
            print(f"Rata-rata nilai mahasiswa: {rata_rata:.2f}")

        elif pilihan == "4":
            penentuan_ranking(data_mahasiswa_list)

        elif pilihan == "5":
            hasil_kelulusan(data_mahasiswa_list)

        elif pilihan == "6":
            simpan_data(data_mahasiswa_list)

        elif pilihan == "7":
            data_mahasiswa_list = baca_data()

        elif pilihan == "8":
            print("Terima kasih telah menggunakan program!")
            break

        else:
            print("Pilihan tidak valid! Silakan coba lagi.")


if __name__ == "__main__":
    menu_utama()