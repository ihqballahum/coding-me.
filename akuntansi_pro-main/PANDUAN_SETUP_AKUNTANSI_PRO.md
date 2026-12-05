# Panduan Lengkap Menjalankan Akuntansi Pro (Laravel) di Laragon

Kabar baiknya: kode di `akuntansi_pro-main.zip` **sudah lengkap** — semua modul (Akun, Jurnal, Buku Besar, Kas & Bank, Supplier, Siswa, Unit, Periode Akuntansi, dan semua Laporan) sudah ada controller, model, view, dan route-nya. Yang membuat "tools" belum bisa diakses biasanya cuma karena database belum tersambung / belum di-migrate, dan asset (CSS/JS) belum di-build. Ikuti langkah di bawah ini urut dari atas.

---

## 1. Persyaratan
Pastikan di Laragon sudah aktif (klik **Start All** di Laragon):
- PHP 8.2 atau lebih baru
- MySQL
- Composer (cek dengan `composer -V` di terminal/cmd)
- Node.js + npm (cek dengan `node -v`)

## 2. Salin project ke folder Laragon
Ekstrak `akuntansi_pro-main.zip` ke folder `C:\laragon\www\akuntansi_pro` (kalau belum di situ).

## 3. Buat database
1. Buka Laragon → klik kanan → **Database** (atau buka phpMyAdmin/HeidiSQL).
2. Buat database baru bernama: `akuntansi_pro`
3. Import salah satu file SQL yang sudah ada di dalam zip project Anda:
   - `db_akuntansi_pro.sql`, **atau**
   - isi dari `db_akuntansi_pro_versi2.zip` (ekstrak dulu, lalu import file `.sql` di dalamnya) — ini kemungkinan versi database yang lebih baru/lengkap, jadi pakai ini kalau tersedia.

   Cara import lewat HeidiSQL (bawaan Laragon): buka database `akuntansi_pro` → klik kanan → **Load SQL file** → pilih file sql-nya → jalankan.

## 4. Salin file `.env`
Saya sudah siapkan file **`.env`** (lihat file terlampir) yang sudah dikonfigurasi untuk MySQL Laragon (host `127.0.0.1`, database `akuntansi_pro`, user `root`, tanpa password — setting default Laragon). 

Taruh file ini di folder utama project (`C:\laragon\www\akuntansi_pro\.env`), sejajar dengan file `artisan`.

> Jika password MySQL Laragon Anda berbeda dari default (kosong), sesuaikan baris `DB_PASSWORD=` di file `.env`.

## 5. Install dependency PHP & JS
Buka terminal (cmd/PowerShell/Terminal Laragon) di folder project, lalu jalankan berurutan:

```bash
composer install
npm install
npm run build
```

`npm run build` akan mengompilasi CSS/JS (Tailwind) — ini penting supaya tampilan dashboard dan semua tools tampil dengan benar, bukan cuma teks polos.

## 6. Migrasi database (jika belum diimport lewat SQL)
Kalau di Langkah 3 Anda **sudah** import file `.sql`, lewati langkah ini.
Kalau **belum** dan ingin database kosong dibuat otomatis dari struktur project:

```bash
php artisan migrate --seed
```

Perintah `--seed` akan otomatis membuat 1 akun uji coba:
- Email: `test@example.com`
- Password: `password`

## 7. Jalankan aplikasi
```bash
php artisan serve
```
Buka browser ke `http://127.0.0.1:8000` — ini persis seperti di screenshot Anda.

## 8. Login / Register untuk bisa akses semua tools
Semua tools (Dashboard, Akun, Jurnal, Buku Besar, Kas & Bank, Supplier, dst) **hanya bisa diakses setelah login**, itu sebabnya di halaman depan hanya tampil landing page + tombol Login/Register.

Dua pilihan:
- **Daftar akun baru**: klik **Register** di menu atas, isi form → langsung bisa login dan akses semua fitur.
- **Pakai akun uji coba** (kalau tadi jalankan `migrate --seed`): login dengan `test@example.com` / `password`.

> Catatan: database dump lama (`db_akuntansi_pro.sql`) sudah punya 1 akun bernama "Herianto", tapi passwordnya terenkripsi (hash) dan saya tidak bisa/tidak akan membuka nilai aslinya. Jadi **paling gampang**: daftar akun baru lewat halaman Register, atau pakai akun uji `test@example.com` dari seeder.

## 9. Daftar tools yang akan bisa Anda akses setelah login
Setelah login, menu/dashboard akan memberi akses ke:
- **Akun (Chart of Accounts)** — kelola daftar akun
- **Jurnal Umum** — input transaksi jurnal
- **Jurnal Penyesuaian** & **Jurnal Penutup**
- **Buku Besar**
- **Kas & Bank**
- **Supplier** (termasuk cetak/print data supplier)
- **Siswa** & **Unit**
- **Periode Akuntansi**
- **Laporan**: Jurnal Umum, Neraca Saldo, Laba Rugi, Neraca, Perubahan Modal, Arus Kas

---

## Kalau masih ada error
Kirim ke saya pesan error yang muncul di layar (screenshot boleh), biasanya penyebabnya salah satu dari:
- `.env` belum sesuai (cek nama database & password MySQL)
- `npm run build` belum dijalankan (tampilan jadi berantakan/rusak)
- Belum `composer install` (muncul error "class not found")
- Tabel `sessions` belum ada — jalankan `php artisan migrate` sekali lagi
