# Data mahasiswa disimpan menggunakan list dan dictionary
data_mahasiswa = []

# fungsi 1 (tambah_mahasiswa) untuk input nama dan nilai
def tambah_mahasiswa(data):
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
def tentukan_grade(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    else:
        return "D"

# fungsi 3 (hitung_rata_rata) untuk mencari rata rata 
def hitung_rata_rata(data):
    if len(data) == 0:
        return 0
    total = 0
    for mahasiswa in data:
        total += mahasiswa["nilai"]
    rata_rata = total / len(data)
    return rata_rata


# fungsi 4 (tampilkan_data) untuk outputnya
def tampilkan_data(data):
    if len(data) == 0:
        print("Belum ada data mahasiswa!")
        return
    print("\n===== DAFTAR NILAI MAHASISWA =====")
    for mahasiswa in data:
        grade = tentukan_grade(mahasiswa["nilai"])
        print("Nama  :", mahasiswa["nama"])
        print("Nilai :", mahasiswa["nilai"])
        print("Grade :", grade)
        print("----------------------------")

# fungsi 5 (tampilkan_ranking) mengurutkan nilai teratas
def tampilkan_ranking(data):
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
def tampilkan_kelulusan(data):
    if len(data) == 0:
        print("Belum ada data mahasiswa!")
        return
    print("\n===== STATUS KELULUSAN =====")
    for mahasiswa in data:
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

#perulangan utnuk memasukan data mahasiswa
while True:
    tambah_mahasiswa(data_mahasiswa)
    pilihan = input("Tambah mahasiswa lagi? (y/n): ").lower()
    if pilihan == "n":
        break

# memanggil fungsi untuk dijalankan
tampilkan_data(data_mahasiswa)
print("Rata-rata:", hitung_rata_rata(data_mahasiswa))
tampilkan_ranking(data_mahasiswa)
tampilkan_kelulusan(data_mahasiswa)
simpan_data(data_mahasiswa)