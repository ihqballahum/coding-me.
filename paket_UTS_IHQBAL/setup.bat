@echo off
REM Jalankan dari folder ini (Laragon Terminal / CMD). Butuh: PHP 8.3+, Composer, MySQL aktif.
set NAMA=ihqbal
set PROYEK=sekolah_%NAMA%

echo [1/6] Membuat project Laravel...
call composer create-project laravel/laravel %PROYEK%
if errorlevel 1 goto gagal

echo [2/6] Menyalin file migration, controller, view, routes...
xcopy /E /Y /I laravel_files %PROYEK%\

cd %PROYEK%

echo [3/6] Mengatur file .env ke MySQL...
powershell -NoProfile -Command "$c=Get-Content .env -Raw; $c=$c -replace '(?m)^#?\s*DB_CONNECTION=.*','DB_CONNECTION=mysql'; $c=$c -replace '(?m)^#?\s*DB_HOST=.*','DB_HOST=127.0.0.1'; $c=$c -replace '(?m)^#?\s*DB_PORT=.*','DB_PORT=3306'; $c=$c -replace '(?m)^#?\s*DB_DATABASE=.*','DB_DATABASE=db_sekolah_ihqbal'; $c=$c -replace '(?m)^#?\s*DB_USERNAME=.*','DB_USERNAME=root'; $c=$c -replace '(?m)^#?\s*DB_PASSWORD=.*','DB_PASSWORD='; Set-Content .env $c"

echo [4/6] Membuat database db_sekolah_ihqbal...
mysql -u root -e "CREATE DATABASE IF NOT EXISTS db_sekolah_ihqbal DEFAULT CHARACTER SET utf8mb4"
if errorlevel 1 goto gagal

echo [5/6] Menjalankan migration...
call php artisan migrate --force
if errorlevel 1 goto gagal

echo [6/6] Mengisi data contoh...
mysql -u root db_sekolah_ihqbal < ..\data_saja_ihqbal.sql
if errorlevel 1 goto gagal

echo Selesai! Buka http://localhost:8000
call php artisan serve
goto fin

:gagal
echo Terjadi kesalahan, baca pesan di atas.
:fin
pause
