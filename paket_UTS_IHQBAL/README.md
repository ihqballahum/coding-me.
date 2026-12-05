# UTS Pemrograman Framework - Laravel (Ihqbal)

Database : `db_sekolah_ihqbal`  |  Tabel : `t_<modul>_ihqbal`

## Isi paket
- `laravel_files/` : migration, controller, view, layout, routes/web.php (ditimpa ke project Laravel)
- `db_sekolah_ihqbal.sql` : database + tabel + data (import langsung lewat phpMyAdmin/HeidiSQL)
- `data_saja_ihqbal.sql` : data saja (dipakai setelah `php artisan migrate`)
- `setup.bat` : otomatis semua langkah di bawah
- `generate.py` : ganti inisial nama -> `python generate.py namaanda`

## Cara A - otomatis (Laragon)
1. Nyalakan Apache + MySQL di Laragon, buka Terminal.
2. Masuk ke folder ini, jalankan `setup.bat`.
3. Buka http://localhost:8000

## Cara B - manual
```
composer create-project laravel/laravel sekolah_ihqbal
```
Salin isi `laravel_files/` ke folder project (timpa). Edit `.env`:
```
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=db_sekolah_ihqbal
DB_USERNAME=root
DB_PASSWORD=
```
Lalu pilih salah satu:
- **Migration**: buat database `db_sekolah_ihqbal` -> `php artisan migrate` -> import `data_saja_ihqbal.sql`
- **Tanpa migration**: import `db_sekolah_ihqbal.sql` saja

```
php artisan serve
```

## Perintah artisan yang setara (sesuai soal no. 3, 4, 7)
```
php artisan make:migration create_table_jurusan_ihqbal --create=t_jurusan_ihqbal
php artisan make:migration create_table_guru_ihqbal --create=t_guru_ihqbal
php artisan make:migration create_table_siswa_ihqbal --create=t_siswa_ihqbal
php artisan make:migration create_table_pelajaran_ihqbal --create=t_pelajaran_ihqbal
php artisan make:migration create_table_kurikulum_ihqbal --create=t_kurikulum_ihqbal
php artisan make:migration create_table_kelas_ihqbal --create=t_kelas_ihqbal
php artisan make:migration create_table_jadwal_ihqbal --create=t_jadwal_ihqbal
php artisan make:migration create_table_nilai_ihqbal --create=t_nilai_ihqbal
php artisan make:controller JurusanControllerIhqbal
php artisan make:controller GuruControllerIhqbal
php artisan make:controller SiswaControllerIhqbal
php artisan make:controller PelajaranControllerIhqbal
php artisan make:controller KurikulumControllerIhqbal
php artisan make:controller KelasControllerIhqbal
php artisan make:controller JadwalControllerIhqbal
php artisan make:controller NilaiControllerIhqbal
```

## Route
| URL | Controller | Tabel | View |
|---|---|---|---|
| /jurusan | JurusanControllerIhqbal | t_jurusan_ihqbal | jurusan_ihqbal.blade.php |
| /guru | GuruControllerIhqbal | t_guru_ihqbal | guru_ihqbal.blade.php |
| /siswa | SiswaControllerIhqbal | t_siswa_ihqbal | siswa_ihqbal.blade.php |
| /pelajaran | PelajaranControllerIhqbal | t_pelajaran_ihqbal | pelajaran_ihqbal.blade.php |
| /kurikulum | KurikulumControllerIhqbal | t_kurikulum_ihqbal | kurikulum_ihqbal.blade.php |
| /kelas | KelasControllerIhqbal | t_kelas_ihqbal | kelas_ihqbal.blade.php |
| /jadwal | JadwalControllerIhqbal | t_jadwal_ihqbal | jadwal_ihqbal.blade.php |
| /nilai | NilaiControllerIhqbal | t_nilai_ihqbal | nilai_ihqbal.blade.php |
| / | (closure) | - | home_ihqbal.blade.php |

/pelajaran = Gambar A, /siswa = Gambar B pada soal.
