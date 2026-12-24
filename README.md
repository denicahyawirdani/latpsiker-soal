# Repo Soal Latpsiker

Sumber Bank Soal aplikasi Latpsiker. `bank.json` adalah isi yang dirilis.

## Menambah atau memperbaiki soal

1. Ubah `bank.json` (atau sumber di `sumber/` lalu jalankan `python3 sumber/susun.py`).
   Panduan Gambar dan pernyataan konsistensi ada di `sumber/tambahan.json`, disalin dari `bank.json` di repo aplikasi.
2. ID Soal permanen. Soal yang keliru diberi `"retired": true`, jangan dihapus. Setelah mengubah `susun.py`,
   pastikan ID soal lama tidak bergeser.
3. Naikkan `versi` (variabel `VERSI` di `susun.py`).
4. Periksa: `java -jar alat/validator.jar bank.json && python3 sumber/periksa.py`
5. Push ke `main`. GitHub Actions memeriksa lalu menerbitkan rilis; aplikasi mengunduhnya sendiri.

`alat/validator.jar` dibuat dari repo aplikasi: `gradle :inti:validatorJar`.
