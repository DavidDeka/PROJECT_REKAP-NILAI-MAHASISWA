# Daftar Kasus Uji dan Hasil Pengujian

**Proyek:** Pencatat Pengeluaran Bulanan (`main.py`)  
**Berkas Uji Otomatis:** `test_main.py`  
**Perintah Pengujian:** `py -m unittest -v test_main.py`

## Ringkasan Hasil
- **Sebelum Perbaikan:** `main.py` masih berupa kerangka awal (hanya mencetak header sambutan) dan `main_py.py` baru berupa menu teks tanpa logika fungsi, validasi input, rekap kategori, pengeluaran terbesar, maupun baca/tulis berkas. Seluruh skenario uji fungsional berstatus **FAIL**.
- **Sesudah Perbaikan:** Seluruh 9 fungsi di `main.py` telah diimplementasikan sesuai kontrak. Pengujian otomatis melalui `test_main.py` menjalankan 9 kelompok pengujian (kasus normal dan kasus batas) dan semuanya berstatus **PASS** (9/9 `ok`).

## Tabel Kasus Uji

| No | Kasus Uji | Masukan / Kondisi | Keluaran yang Diharapkan | Sebelum Perbaikan | Sesudah Perbaikan |
|----|-----------|-------------------|--------------------------|-------------------|-------------------|
| 1 | Tambah pengeluaran normal | `nama="Makan Siang"`, `kategori="Makanan"`, `nominal=25000` | Mengembalikan `True`, data masuk ke list sebagai dictionary | FAIL | PASS |
| 2 | Nama pengeluaran kosong / spasi | `nama=""` atau `"   "` | Ditolak, mengembalikan `False`, list tidak berubah | FAIL | PASS |
| 3 | Kategori pengeluaran kosong / spasi | `kategori=""` atau `"   "` | Ditolak, mengembalikan `False`, list tidak berubah | FAIL | PASS |
| 4 | Nominal bukan angka / boolean | `nominal="sepuluh"` atau `True` | Ditolak, mengembalikan `False`, program tidak crash | FAIL | PASS |
| 5 | Nominal bernilai 0 atau negatif | `nominal=0` atau `-5000` | Ditolak, mengembalikan `False`, list tidak berubah | FAIL | PASS |
| 6 | Tampilkan pengeluaran saat data kosong | `data=[]` | Menampilkan pesan `"Belum ada data pengeluaran."` | FAIL | PASS |
| 7 | Tampilkan pengeluaran saat ada data | `data=[{"nama":"Bensin", ...}]` | Menampilkan daftar bernomor lengkap dengan nominal | FAIL | PASS |
| 8 | Hitung total pengeluaran (kosong & isi) | `[]` dan `[15000, 20000]` | Mengembalikan `0` untuk kosong dan `35000` untuk isi | FAIL | PASS |
| 9 | Rekap per kategori (kosong & beda huruf) | `[]` dan `[{"kategori":"makanan",20000}, {"kategori":"Makanan",15000}, {"kategori":"Transport",12000}]` | `{}` untuk kosong; `{"Makanan": 35000, "Transport": 12000}` | FAIL | PASS |
| 10 | Cari pengeluaran terbesar (kosong & isi) | `[]` dan daftar berisi `18000`, `250000`, `250000` | `None` untuk kosong; item pertama bernominal terbesar (`Listrik`) | FAIL | PASS |
| 11 | Hapus pengeluaran (kosong, indeks salah, valid) | `[]`, nomor `0`, `3`, `"1"`, lalu `1` | `None` jika tidak valid/kosong; menghapus & mengembalikan item ke-1 jika valid | FAIL | PASS |
| 12 | Muat data saat file belum ada | `nama_file` belum ada | Menampilkan info berkas belum tersedia, mengembalikan `[]` tanpa error | FAIL | PASS |
| 13 | Simpan & muat data normal | Simpan `[Tiket, 45000]` lalu muat ulang | `simpan_data` mengembalikan `True`; `muat_data` mengembalikan data sama | FAIL | PASS |
| 14 | Muat data saat file JSON rusak | Berkas berisi `"{json rusak!!!"` | Menampilkan peringatan berkas rusak, mengembalikan `[]` tanpa crash | FAIL | PASS |
| 15 | Alur menu interaktif dengan input salah | Menu `"99"`, nominal `"abc"`, lalu input valid & keluar `"8"` | Menampilkan pesan error tanpa berhenti, lalu memproses input valid hingga keluar | FAIL | PASS |
