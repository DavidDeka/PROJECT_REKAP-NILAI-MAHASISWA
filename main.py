"""
Program Pencatat Pengeluaran Bulanan (Expense Tracker)
Dasar Pemrograman - Semester Ganjil 2026/2027

Catatan Penggunaan Alat Bantu AI:
- Spesifikasi dan kontrak awal disusun sendiri pada berkas spesifikasi.txt,
  rencana_tahapan.txt, KONTRAK FUNGSI 1-3, dan rancangan_fungsi.txt.
- Kode di bawah ini dilengkapi menggunakan alat bantu AI berdasarkan spesifikasi tersebut.
"""

import json


# Prompt AI: "Implementasikan fungsi tambah_pengeluaran(data, nama, kategori, nominal)
# sesuai kontrak: validasi data berupa list, nama dan kategori tidak kosong,
# serta nominal berupa bilangan bulat lebih dari 0. Kembalikan True jika berhasil
# dan False jika tidak valid."
def tambah_pengeluaran(data, nama, kategori, nominal):
    """Menambahkan satu data pengeluaran ke dalam list setelah validasi.

    Kontrak:
    - Parameter:
        data (list): List penyimpan dictionary pengeluaran.
        nama (str): Nama pengeluaran (tidak boleh kosong).
        kategori (str): Kategori pengeluaran (tidak boleh kosong).
        nominal (int): Nominal pengeluaran dalam rupiah (harus > 0).
    - Return:
        bool: True jika data valid dan berhasil ditambahkan, False jika tidak valid.
    - Prasyarat:
        data harus bertipe list; nama dan kategori bertipe str non-kosong;
        nominal bertipe int (bukan bool) bernilai > 0.
    - Kasus batas:
        nama kosong, kategori kosong, nominal <= 0, atau nominal bukan int -> ditolak (False).
    """
    if not isinstance(data, list):
        return False
    if not isinstance(nama, str) or not isinstance(kategori, str):
        return False

    nama_bersih = nama.strip()
    kategori_bersih = kategori.strip()
    if not nama_bersih or not kategori_bersih:
        return False

    if isinstance(nominal, bool) or not isinstance(nominal, int) or nominal <= 0:
        return False

    data.append({
        "nama": nama_bersih,
        "kategori": kategori_bersih,
        "nominal": nominal,
    })
    return True


# Prompt AI: "Implementasikan fungsi tampilkan_pengeluaran(data) untuk menampilkan
# seluruh daftar pengeluaran secara rapi, dan tampilkan pesan 'Belum ada data
# pengeluaran.' jika list kosong."
def tampilkan_pengeluaran(data):
    """Menampilkan seluruh daftar pengeluaran ke layar.

    Kontrak:
    - Parameter:
        data (list): List berisi dictionary pengeluaran.
    - Return:
        None
    - Prasyarat:
        data bertipe list.
    - Kasus batas:
        Jika data kosong atau bukan list, tampilkan "Belum ada data pengeluaran.".
    """
    if not isinstance(data, list) or len(data) == 0:
        print("Belum ada data pengeluaran.")
        return

    print("\n--- DAFTAR PENGELUARAN ---")
    for indeks, item in enumerate(data, start=1):
        nama = item.get("nama", "-")
        kategori = item.get("kategori", "-")
        nominal = item.get("nominal", 0)
        print(f"{indeks}. {nama} | Kategori: {kategori} | Rp{nominal:,}")


# Prompt AI: "Implementasikan fungsi hitung_total_pengeluaran(data) yang mengembalikan
# total seluruh nominal pengeluaran, atau 0 jika data kosong."
def hitung_total_pengeluaran(data):
    """Menghitung total nominal seluruh pengeluaran.

    Kontrak:
    - Parameter:
        data (list): List berisi dictionary pengeluaran.
    - Return:
        int: Jumlah seluruh nominal pengeluaran (0 jika data kosong).
    - Prasyarat:
        data bertipe list dan setiap elemen memiliki kunci 'nominal' bernilai int.
    - Kasus batas:
        List kosong mengembalikan 0.
    """
    if not isinstance(data, list) or len(data) == 0:
        return 0

    total = 0
    for item in data:
        if isinstance(item, dict) and isinstance(item.get("nominal"), int):
            total += item["nominal"]
    return total


# Prompt AI: "Implementasikan fungsi rekap_per_kategori(data) yang mengelompokkan
# dan menjumlahkan pengeluaran per kategori menggunakan dictionary."
def rekap_per_kategori(data):
    """Menghitung total pengeluaran untuk masing-masing kategori.

    Kontrak:
    - Parameter:
        data (list): List berisi dictionary pengeluaran.
    - Return:
        dict: Dictionary dengan kunci nama kategori (str) dan nilai total nominal (int).
              Mengembalikan {} jika data kosong.
    - Prasyarat:
        data bertipe list.
    - Kasus batas:
        List kosong mengembalikan dictionary kosong {}.
        Nama kategori dengan huruf besar/kecil berbeda dinormalisasi agar konsisten.
    """
    if not isinstance(data, list) or len(data) == 0:
        return {}

    rekap = {}
    for item in data:
        if not isinstance(item, dict):
            continue
        kategori = str(item.get("kategori", "")).strip()
        nominal = item.get("nominal", 0)
        if not kategori or isinstance(nominal, bool) or not isinstance(nominal, int):
            continue
        kunci = kategori.title()
        rekap[kunci] = rekap.get(kunci, 0) + nominal
    return rekap


# Prompt AI: "Implementasikan fungsi cari_pengeluaran_terbesar(data) untuk mencari
# item pengeluaran dengan nominal tertinggi, atau None jika data kosong."
def cari_pengeluaran_terbesar(data):
    """Mencari satu data pengeluaran dengan nominal terbesar.

    Kontrak:
    - Parameter:
        data (list): List berisi dictionary pengeluaran.
    - Return:
        dict | None: Dictionary pengeluaran dengan nominal tertinggi, atau None jika kosong.
    - Prasyarat:
        data bertipe list.
    - Kasus batas:
        List kosong mengembalikan None. Jika ada nominal sama besar, ambil yang pertama.
    """
    if not isinstance(data, list) or len(data) == 0:
        return None

    terbesar = None
    for item in data:
        if not isinstance(item, dict):
            continue
        nominal = item.get("nominal")
        if isinstance(nominal, bool) or not isinstance(nominal, int):
            continue
        if terbesar is None or nominal > terbesar["nominal"]:
            terbesar = item
    return terbesar


# Prompt AI: "Implementasikan fungsi hapus_pengeluaran(data, nomor) untuk menghapus
# data pengeluaran berdasarkan nomor urut (mulai dari 1) dengan validasi indeks."
def hapus_pengeluaran(data, nomor):
    """Menghapus data pengeluaran berdasarkan nomor urut (berbasis 1).

    Kontrak:
    - Parameter:
        data (list): List berisi dictionary pengeluaran.
        nomor (int): Nomor urut item yang akan dihapus (1 .. len(data)).
    - Return:
        dict | None: Data pengeluaran yang dihapus jika berhasil, atau None jika gagal.
    - Prasyarat:
        data bertipe list tidak kosong; nomor bertipe int dalam rentang 1..len(data).
    - Kasus batas:
        List kosong, nomor <= 0, nomor > len(data), atau nomor bukan int -> return None.
    """
    if not isinstance(data, list) or len(data) == 0:
        return None
    if isinstance(nomor, bool) or not isinstance(nomor, int):
        return None
    if nomor < 1 or nomor > len(data):
        return None

    return data.pop(nomor - 1)


# Prompt AI: "Implementasikan fungsi simpan_data(data, nama_file) dan muat_data(nama_file)
# untuk menulis dan membaca data pengeluaran ke/dari berkas teks berformat JSON,
# termasuk penanganan file belum ada atau rusak."
def simpan_data(data, nama_file="pengeluaran.json"):
    """Menyimpan daftar pengeluaran ke berkas teks berformat JSON.

    Kontrak:
    - Parameter:
        data (list): List berisi dictionary pengeluaran.
        nama_file (str): Nama berkas tujuan (default: 'pengeluaran.json').
    - Return:
        bool: True jika penyimpanan berhasil, False jika gagal.
    - Prasyarat:
        data bertipe list; nama_file bertipe str non-kosong.
    - Kasus batas:
        Jika berkas belum ada, berkas baru dibuat. Jika gagal menulis (OSError), return False.
    """
    if not isinstance(data, list) or not isinstance(nama_file, str) or not nama_file.strip():
        return False

    try:
        with open(nama_file, "w", encoding="utf-8") as berkas:
            json.dump(data, berkas, indent=2, ensure_ascii=False)
        return True
    except OSError as error:
        print(f"Gagal menyimpan data ke '{nama_file}': {error}")
        return False


def muat_data(nama_file="pengeluaran.json"):
    """Memuat daftar pengeluaran dari berkas teks berformat JSON.

    Kontrak:
    - Parameter:
        nama_file (str): Nama berkas sumber (default: 'pengeluaran.json').
    - Return:
        list: List berisi dictionary pengeluaran yang valid. Mengembalikan [] jika
              berkas belum tersedia, kosong, atau rusak.
    - Prasyarat:
        nama_file bertipe str non-kosong.
    - Kasus batas:
        FileNotFoundError -> tampilkan pesan dan kembalikan [].
        JSONDecodeError / format bukan list -> tampilkan pesan kesalahan dan kembalikan [].
    """
    if not isinstance(nama_file, str) or not nama_file.strip():
        return []

    try:
        with open(nama_file, "r", encoding="utf-8") as berkas:
            isi = json.load(berkas)
    except FileNotFoundError:
        print(f"Info: Berkas '{nama_file}' belum tersedia. Memulai dengan data kosong.")
        return []
    except (json.JSONDecodeError, OSError):
        print(f"Peringatan: Berkas '{nama_file}' rusak atau tidak dapat dibaca. Memulai dengan data kosong.")
        return []

    if not isinstance(isi, list):
        print(f"Peringatan: Format data pada '{nama_file}' tidak valid. Memulai dengan data kosong.")
        return []

    data_valid = []
    for item in isi:
        if isinstance(item, dict):
            tambah_pengeluaran(
                data_valid,
                item.get("nama", ""),
                item.get("kategori", ""),
                item.get("nominal", 0),
            )
    return data_valid


# Prompt AI: "Implementasikan fungsi menu_utama(nama_file) sebagai loop interaktif CLI
# dengan validasi masukan angka agar program tidak berhenti karena error saat input tidak valid."
def baca_angka_bulat(pesan):
    """Membaca input bilangan bulat dari pengguna tanpa crash saat input bukan angka.

    Kontrak:
    - Parameter:
        pesan (str): Teks prompt yang ditampilkan ke pengguna.
    - Return:
        int | None: Bilangan bulat yang dimasukkan pengguna, atau None jika tidak valid.
    """
    try:
        teks = input(pesan).strip()
    except (EOFError, KeyboardInterrupt):
        return None

    try:
        return int(teks)
    except ValueError:
        return None


def menu_utama(nama_file="pengeluaran.json"):
    """Menjalankan menu utama interaktif program Pencatat Pengeluaran Bulanan.

    Kontrak:
    - Parameter:
        nama_file (str): Nama berkas penyimpanan data (default: 'pengeluaran.json').
    - Return:
        None
    - Prasyarat:
        Dijalankan pada terminal interaktif.
    - Kasus batas:
        Pilihan menu tidak valid atau input non-angka ditangani tanpa menghentikan program.
    """
    data = muat_data(nama_file)

    while True:
        print("\n==============================")
        print("      EXPENSE TRACKER")
        print("==============================")
        print("1. Tambah Pengeluaran")
        print("2. Lihat Daftar Pengeluaran")
        print("3. Lihat Total Pengeluaran")
        print("4. Rekap per Kategori")
        print("5. Lihat Pengeluaran Terbesar")
        print("6. Hapus Pengeluaran")
        print("7. Simpan Data")
        print("8. Keluar")
        print("==============================")

        try:
            pilihan = input("Pilih menu (1-8): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nProgram dihentikan.")
            break

        if pilihan == "1":
            nama = input("Nama pengeluaran: ")
            kategori = input("Kategori pengeluaran: ")
            nominal = baca_angka_bulat("Nominal pengeluaran (Rp): ")
            if nominal is None:
                print("Input tidak valid: nominal harus berupa angka bulat.")
            elif tambah_pengeluaran(data, nama, kategori, nominal):
                print("Pengeluaran berhasil ditambahkan.")
            else:
                print("Gagal menambahkan: pastikan nama & kategori tidak kosong, serta nominal > 0.")

        elif pilihan == "2":
            tampilkan_pengeluaran(data)

        elif pilihan == "3":
            total = hitung_total_pengeluaran(data)
            print(f"Total seluruh pengeluaran: Rp{total:,}")

        elif pilihan == "4":
            rekap = rekap_per_kategori(data)
            if not rekap:
                print("Belum ada data pengeluaran.")
            else:
                print("\n--- REKAP PER KATEGORI ---")
                for kat, total_kat in rekap.items():
                    print(f"- {kat}: Rp{total_kat:,}")

        elif pilihan == "5":
            terbesar = cari_pengeluaran_terbesar(data)
            if terbesar is None:
                print("Belum ada data pengeluaran.")
            else:
                print(
                    f"Pengeluaran terbesar: {terbesar['nama']} "
                    f"({terbesar['kategori']}) sebesar Rp{terbesar['nominal']:,}"
                )

        elif pilihan == "6":
            if not data:
                print("Belum ada data pengeluaran yang dapat dihapus.")
                continue
            tampilkan_pengeluaran(data)
            nomor = baca_angka_bulat("Masukkan nomor pengeluaran yang ingin dihapus: ")
            if nomor is None:
                print("Input tidak valid: nomor harus berupa angka.")
            else:
                terhapus = hapus_pengeluaran(data, nomor)
                if terhapus is None:
                    print("Nomor tidak ditemukan.")
                else:
                    print(f"Pengeluaran '{terhapus['nama']}' berhasil dihapus.")

        elif pilihan == "7":
            if simpan_data(data, nama_file):
                print(f"Data berhasil disimpan ke '{nama_file}'.")

        elif pilihan == "8":
            simpan_data(data, nama_file)
            print("Data disimpan. Program ditutup.")
            break

        else:
            print("Pilihan tidak valid! Silakan pilih angka 1 sampai 8.")


if __name__ == "__main__":
    menu_utama()
