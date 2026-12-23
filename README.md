# Repo Soal Latpsiker

Sumber Bank Soal aplikasi Latpsiker. `bank.json` adalah isi yang dirilis.

## Menambah atau memperbaiki soal

1. Ubah `bank.json` (atau sumber di `sumber/` lalu jalankan `python3 sumber/susun.py`).
2. ID Soal permanen. Soal yang keliru diberi `"retired": true`, jangan dihapus. Setelah mengubah `susun.py`,
   pastikan ID soal lama tidak bergeser.
3. Naikkan `versi` (variabel `VERSI` di `susun.py`).
4. Periksa: `java -jar alat/validator.jar bank.json && python3 sumber/periksa.py`
5. Push ke `main`. Otomatisasi rilis ada di `ci/rilis.yml`; pindahkan ke `.github/workflows/` setelah login `gh` punya izin `workflow`.

`alat/validator.jar` dibuat dari repo aplikasi: `gradle :inti:validatorJar`.
