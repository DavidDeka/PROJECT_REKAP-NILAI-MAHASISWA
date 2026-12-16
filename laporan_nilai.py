
# TUGAS 9: FUNGSI
# Sistem Laporan Kepuasan Pelanggan Laundry

# Prompt AI:
# Buat tiga fungsi yaitu rata_rata_kelas,
# daftar_di_atas_rata, dan ringkasan.
# Setiap fungsi menerima dictionary data_nilai.
# Buat fungsi cetak_laporan untuk menampilkan laporan.
# Tangani data kosong dan gunakan Python sederhana.

# 1. Fungsi menghitung rata-rata kepuasan pelanggan
def rata_rata_kelas(data_nilai):
    if len(data_nilai) == 0:
        return 0

    total = sum(data_nilai.values())
    rata_rata = total / len(data_nilai)

    return rata_rata


# 2. Fungsi mencari pelanggan di atas rata-rata
def daftar_di_atas_rata(data_nilai):
    rata = rata_rata_kelas(data_nilai)
    hasil = []

    for nama, nilai in data_nilai.items():
        if nilai > rata:
            hasil.append(nama)

    return hasil


# 3. Fungsi mencari nilai tertinggi dan terendah
def ringkasan(data_nilai):
    nama_tertinggi = None
    nilai_tertinggi = None
    nama_terendah = None
    nilai_terendah = None

    for nama, nilai in data_nilai.items():
        if nama_tertinggi is None or nilai > nilai_tertinggi:
            nama_tertinggi = nama
            nilai_tertinggi = nilai

        if nama_terendah is None or nilai < nilai_terendah:
            nama_terendah = nama
            nilai_terendah = nilai

    return (nama_tertinggi, nilai_tertinggi,
            nama_terendah, nilai_terendah)


# 4. Fungsi mencetak laporan

def cetak_laporan(data_nilai):
    if len(data_nilai) == 0:
        print("Belum ada data.")
        return

    rata = rata_rata_kelas(data_nilai)
    daftar = daftar_di_atas_rata(data_nilai)
    hasil = ringkasan(data_nilai)

    print("Rata-rata:", rata)
    print("Di atas rata-rata:", daftar)
    print("Tertinggi:", hasil[0], "(", hasil[1], ")")
    print("Terendah:", hasil[2], "(", hasil[3], ")")


# 5. Data  pelanggan laundry
data_nilai = {
    "Budi": 85,
    "Sari": 90,
    "Dewi": 78,
    "Andi": 70
}

# Menampilkan laporan
cetak_laporan(data_nilai)

# =================================
# PENGUJIAN SETIAP FUNGSI
# =================================

data_uji = {
    "Budi": 85,
    "Sari": 90,
    "Dewi": 78,
    "Andi": 70
}

print("\n--- UJI FUNGSI RATA-RATA ---")
print(rata_rata_kelas(data_uji))

print("\n--- UJI FUNGSI DI ATAS RATA-RATA ---")
print(daftar_di_atas_rata(data_uji))

print("\n--- UJI FUNGSI RINGKASAN ---")
print(ringkasan(data_uji))

print("\n--- UJI DATA KOSONG ---")
print(rata_rata_kelas({}))
print(daftar_di_atas_rata({}))
# PENGUJIAN NORMAL
data_uji = {
    "Budi": 85,
    "Sari": 90,
    "Dewi": 78,
    "Andi": 70
}

cetak_laporan(data_uji)

# PENGUJIAN TAMBAHAN 1: NILAI SAMA

print("\n--- PENGUJIAN NILAI SAMA ---")

data_uji_sama = {
    "Budi": 90,
    "Sari": 90,
    "Dewi": 70
}

cetak_laporan(data_uji_sama)
