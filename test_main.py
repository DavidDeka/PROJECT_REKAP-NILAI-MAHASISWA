"""
Pengujian Otomatis Program Pencatat Pengeluaran Bulanan (main.py)
Menguji kasus normal dan seluruh kasus batas sesuai spesifikasi.
"""

import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import main


class TestExpenseTracker(unittest.TestCase):
    def test_tambah_pengeluaran_normal(self):
        data = []
        hasil = main.tambah_pengeluaran(data, "Makan Siang", "Makanan", 25000)
        self.assertTrue(hasil)
        self.assertEqual(len(data), 1)
        self.assertEqual(
            data[0],
            {"nama": "Makan Siang", "kategori": "Makanan", "nominal": 25000},
        )

    def test_tambah_pengeluaran_kasus_batas(self):
        data = []
        # Nama kosong
        self.assertFalse(main.tambah_pengeluaran(data, "", "Makanan", 10000))
        self.assertFalse(main.tambah_pengeluaran(data, "   ", "Makanan", 10000))
        # Kategori kosong
        self.assertFalse(main.tambah_pengeluaran(data, "Kopi", "", 10000))
        self.assertFalse(main.tambah_pengeluaran(data, "Kopi", "   ", 10000))
        # Nominal huruf / bukan int / bool
        self.assertFalse(main.tambah_pengeluaran(data, "Kopi", "Minuman", "sepuluh"))
        self.assertFalse(main.tambah_pengeluaran(data, "Kopi", "Minuman", True))
        # Nominal 0 dan negatif
        self.assertFalse(main.tambah_pengeluaran(data, "Kopi", "Minuman", 0))
        self.assertFalse(main.tambah_pengeluaran(data, "Kopi", "Minuman", -5000))
        # Data bukan list
        self.assertFalse(main.tambah_pengeluaran("bukan_list", "Kopi", "Minuman", 5000))
        self.assertEqual(data, [])

    def test_tampilkan_pengeluaran_kosong_dan_isi(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            main.tampilkan_pengeluaran([])
        self.assertIn("Belum ada data pengeluaran.", buf.getvalue())

        data = [{"nama": "Bensin", "kategori": "Transport", "nominal": 30000}]
        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            main.tampilkan_pengeluaran(data)
        keluaran = buf2.getvalue()
        self.assertIn("Bensin", keluaran)
        self.assertIn("Transport", keluaran)
        self.assertIn("Rp30,000", keluaran)

    def test_hitung_total_pengeluaran(self):
        self.assertEqual(main.hitung_total_pengeluaran([]), 0)
        data = [
            {"nama": "A", "kategori": "Makan", "nominal": 15000},
            {"nama": "B", "kategori": "Transport", "nominal": 20000},
        ]
        self.assertEqual(main.hitung_total_pengeluaran(data), 35000)

    def test_rekap_per_kategori(self):
        self.assertEqual(main.rekap_per_kategori([]), {})
        data = [
            {"nama": "Nasi Goreng", "kategori": "makanan", "nominal": 20000},
            {"nama": "Bakso", "kategori": "Makanan", "nominal": 15000},
            {"nama": "Ojek", "kategori": "Transport", "nominal": 12000},
        ]
        self.assertEqual(
            main.rekap_per_kategori(data),
            {"Makanan": 35000, "Transport": 12000},
        )

    def test_cari_pengeluaran_terbesar(self):
        self.assertIsNone(main.cari_pengeluaran_terbesar([]))
        data = [
            {"nama": "Kopi", "kategori": "Minuman", "nominal": 18000},
            {"nama": "Listrik", "kategori": "Tagihan", "nominal": 250000},
            {"nama": "Internet", "kategori": "Tagihan", "nominal": 250000},
        ]
        terbesar = main.cari_pengeluaran_terbesar(data)
        self.assertEqual(terbesar["nama"], "Listrik")
        self.assertEqual(terbesar["nominal"], 250000)

    def test_hapus_pengeluaran(self):
        data = []
        self.assertIsNone(main.hapus_pengeluaran(data, 1))

        data = [
            {"nama": "Buku", "kategori": "Kuliah", "nominal": 50000},
            {"nama": "Pulpen", "kategori": "Kuliah", "nominal": 5000},
        ]
        self.assertIsNone(main.hapus_pengeluaran(data, 0))
        self.assertIsNone(main.hapus_pengeluaran(data, 3))
        self.assertIsNone(main.hapus_pengeluaran(data, "1"))

        terhapus = main.hapus_pengeluaran(data, 1)
        self.assertEqual(terhapus["nama"], "Buku")
        self.assertEqual(len(data), 1)

    def test_simpan_dan_muat_data(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path_file = os.path.join(tmpdir, "uji_pengeluaran.json")

            # File belum ada -> kembalikan []
            buf = io.StringIO()
            with redirect_stdout(buf):
                hasil_awal = main.muat_data(path_file)
            self.assertEqual(hasil_awal, [])
            self.assertIn("belum tersedia", buf.getvalue())

            # Simpan lalu muat ulang
            data = [{"nama": "Tiket", "kategori": "Transport", "nominal": 45000}]
            self.assertTrue(main.simpan_data(data, path_file))
            hasil_muat = main.muat_data(path_file)
            self.assertEqual(hasil_muat, data)

            # File rusak -> kembalikan [] tanpa crash
            with open(path_file, "w", encoding="utf-8") as f:
                f.write("{json rusak!!!")
            buf_rusak = io.StringIO()
            with redirect_stdout(buf_rusak):
                hasil_rusak = main.muat_data(path_file)
            self.assertEqual(hasil_rusak, [])
            self.assertIn("rusak", buf_rusak.getvalue())

    def test_menu_utama_interaktif_validasi_input(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path_file = os.path.join(tmpdir, "menu_uji.json")
            # Simulasi: menu tidak valid ("99"), tambah dengan nominal huruf ("abc"),
            # tambah valid ("1", "Sarapan", "Makan", "15000"), lihat rekap ("4"), keluar ("8")
            inputs = [
                "99",
                "1", "Sarapan", "Makan", "abc",
                "1", "Sarapan", "Makan", "15000",
                "4",
                "8",
            ]
            buf = io.StringIO()
            with patch("builtins.input", side_effect=inputs), redirect_stdout(buf):
                main.menu_utama(path_file)

            output = buf.getvalue()
            self.assertIn("Pilihan tidak valid!", output)
            self.assertIn("nominal harus berupa angka bulat", output)
            self.assertIn("Pengeluaran berhasil ditambahkan.", output)
            self.assertIn("Makan: Rp15,000", output)
            self.assertIn("Program ditutup.", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
