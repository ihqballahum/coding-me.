#!/usr/bin/env python3
"""
Generator paket UTS Pemrograman Framework (Laravel).
Pemakaian:  python generate.py <inisial_nama>      contoh: python generate.py budi
Hasil    :  folder paket_uts_<inisial> + file zip.
"""
import os
import sys
import shutil

NAME = (sys.argv[1] if len(sys.argv) > 1 else "budi").strip().lower()
CAP = NAME.capitalize()
OUT = f"paket_uts_{NAME}"
APP = os.path.join(OUT, "laravel_files")
DB = f"db_sekolah_{NAME}"
STAMP = "2026_11_16_"

# kind: str(len) | fk(ref key) | time | dec | text
MODULES = [
    dict(
        key="jurusan", cls="Jurusan", title="Data Jurusan", unique="kode_jurusan",
        fields=[("kode_jurusan", "str", 20), ("nama_jurusan", "str", 100)],
        rows=[(1, "JR-01", "Teknik Komputer Jaringan"), (2, "JR-02", "Rekayasa Perangkat Lunak"), (3, "JR-03", "Multimedia")],
        query="DB::table('t_jurusan_@@')->orderBy('id')->get()",
        cols=[("Kode", "kode_jurusan"), ("Nama Jurusan", "nama_jurusan")],
    ),
    dict(
        key="guru", cls="Guru", title="Data Guru", unique="nip",
        fields=[("nip", "str", 20), ("nama_guru", "str", 100), ("jenis_kelamin", "str", 1)],
        rows=[(1, "198001", "Herianto, M.Kom", "L"), (2, "198502", "Siti Aminah, S.Pd", "P"),
              (3, "199003", "Ahmad Fauzi, S.Pd", "L"), (4, "198804", "Rina Marlina, S.Kom", "P")],
        query="DB::table('t_guru_@@')->orderBy('nip')->get()",
        cols=[("NIP", "nip"), ("Nama Guru", "nama_guru"), ("L/P", "jenis_kelamin")],
    ),
    dict(
        key="siswa", cls="Siswa", title="Data Siswa", unique="nis",
        fields=[("nis", "str", 20), ("nama_siswa", "str", 100), ("jenis_kelamin", "str", 1), ("jurusan_id", "fk", "jurusan")],
        rows=[(1, "101", "Roni Satria", "L", 1), (2, "102", "Budiman Halim", "L", 2),
              (3, "103", "Syafrizal", "L", 2), (4, "104", "Juniwong", "L", 3)],
        query="DB::table('t_siswa_@@')->orderBy('nis')->get()",
        cols=[("NIS", "nis"), ("Nama Siswa", "nama_siswa")],
    ),
    dict(
        key="pelajaran", cls="Pelajaran", title="Data Pelajaran", unique="kode_pelajaran",
        fields=[("kode_pelajaran", "str", 20), ("nama_pelajaran", "str", 100)],
        rows=[(1, "PL-1", "Matematika"), (2, "PL-2", "Bahasa Inggris"), (3, "PL-3", "Bahasa Indonesia"),
              (4, "PL-4", "Pancasila"), (5, "PL-5", "Fisika")],
        query="DB::table('t_pelajaran_@@')->orderBy('id')->get()",
        cols=[("Kode", "kode_pelajaran"), ("Nama Pelajaran", "nama_pelajaran")],
    ),
    dict(
        key="kurikulum", cls="Kurikulum", title="Data Kurikulum", unique="kode_kurikulum",
        fields=[("kode_kurikulum", "str", 20), ("nama_kurikulum", "str", 100), ("tahun", "str", 4), ("keterangan", "text", None)],
        rows=[(1, "KUR-01", "Kurikulum 2013", "2013", "Kurikulum berbasis kompetensi"),
              (2, "KUR-02", "Kurikulum Merdeka", "2022", "Pembelajaran berbasis projek")],
        query="DB::table('t_kurikulum_@@')->orderBy('id')->get()",
        cols=[("Kode", "kode_kurikulum"), ("Nama Kurikulum", "nama_kurikulum"), ("Tahun", "tahun"), ("Keterangan", "keterangan")],
    ),
    dict(
        key="kelas", cls="Kelas", title="Data Kelas", unique="kode_kelas",
        fields=[("kode_kelas", "str", 20), ("nama_kelas", "str", 50), ("jurusan_id", "fk", "jurusan"),
                ("guru_id", "fk", "guru"), ("kurikulum_id", "fk", "kurikulum")],
        rows=[(1, "KLS-X1", "X RPL 1", 2, 2, 2), (2, "KLS-X2", "X TKJ 1", 1, 3, 2), (3, "KLS-XI1", "XI MM 1", 3, 4, 1)],
        query=("DB::table('t_kelas_@@ as k')\n"
               "            ->leftJoin('t_jurusan_@@ as j', 'j.id', '=', 'k.jurusan_id')\n"
               "            ->leftJoin('t_guru_@@ as g', 'g.id', '=', 'k.guru_id')\n"
               "            ->leftJoin('t_kurikulum_@@ as r', 'r.id', '=', 'k.kurikulum_id')\n"
               "            ->select('k.kode_kelas', 'k.nama_kelas', 'j.nama_jurusan', 'g.nama_guru as wali_kelas', 'r.nama_kurikulum')\n"
               "            ->orderBy('k.id')->get()"),
        cols=[("Kode", "kode_kelas"), ("Nama Kelas", "nama_kelas"), ("Jurusan", "nama_jurusan"),
              ("Wali Kelas", "wali_kelas"), ("Kurikulum", "nama_kurikulum")],
    ),
    dict(
        key="jadwal", cls="Jadwal", title="Data Jadwal Pelajaran", unique=None,
        fields=[("kelas_id", "fk", "kelas"), ("pelajaran_id", "fk", "pelajaran"), ("guru_id", "fk", "guru"),
                ("hari", "str", 10), ("jam_mulai", "time", None), ("jam_selesai", "time", None)],
        rows=[(1, 1, 1, 1, "Senin", "07:30:00", "09:00:00"), (2, 1, 2, 2, "Senin", "09:15:00", "10:45:00"),
              (3, 2, 5, 3, "Selasa", "07:30:00", "09:00:00"), (4, 3, 3, 4, "Rabu", "10:00:00", "11:30:00"),
              (5, 2, 4, 2, "Kamis", "08:00:00", "09:30:00")],
        query=("DB::table('t_jadwal_@@ as j')\n"
               "            ->join('t_kelas_@@ as k', 'k.id', '=', 'j.kelas_id')\n"
               "            ->join('t_pelajaran_@@ as p', 'p.id', '=', 'j.pelajaran_id')\n"
               "            ->join('t_guru_@@ as g', 'g.id', '=', 'j.guru_id')\n"
               "            ->select('k.nama_kelas', 'p.nama_pelajaran', 'g.nama_guru', 'j.hari', 'j.jam_mulai', 'j.jam_selesai')\n"
               "            ->orderBy('j.id')->get()"),
        cols=[("Kelas", "nama_kelas"), ("Pelajaran", "nama_pelajaran"), ("Guru", "nama_guru"),
              ("Hari", "hari"), ("Mulai", "jam_mulai"), ("Selesai", "jam_selesai")],
    ),
    dict(
        key="nilai", cls="Nilai", title="Data Nilai", unique=None,
        fields=[("siswa_id", "fk", "siswa"), ("pelajaran_id", "fk", "pelajaran"), ("tugas", "dec", None),
                ("uts", "dec", None), ("uas", "dec", None), ("semester", "str", 10)],
        rows=[(1, 1, 1, 80, 75, 85, "Ganjil"), (2, 1, 2, 78, 80, 82, "Ganjil"), (3, 2, 1, 90, 85, 88, "Ganjil"),
              (4, 3, 5, 70, 65, 75, "Ganjil"), (5, 4, 3, 85, 90, 92, "Ganjil")],
        query=("DB::table('t_nilai_@@ as n')\n"
               "            ->join('t_siswa_@@ as s', 's.id', '=', 'n.siswa_id')\n"
               "            ->join('t_pelajaran_@@ as p', 'p.id', '=', 'n.pelajaran_id')\n"
               "            ->select('s.nis', 's.nama_siswa', 'p.nama_pelajaran', 'n.tugas', 'n.uts', 'n.uas', 'n.semester',\n"
               "                DB::raw('ROUND(n.tugas*0.2 + n.uts*0.3 + n.uas*0.5, 2) as nilai_akhir'))\n"
               "            ->orderBy('n.id')->get()"),
        cols=[("NIS", "nis"), ("Nama Siswa", "nama_siswa"), ("Pelajaran", "nama_pelajaran"), ("Tugas", "tugas"),
              ("UTS", "uts"), ("UAS", "uas"), ("Nilai Akhir", "nilai_akhir"), ("Semester", "semester")],
    ),
]


def tbl(key):
    return f"t_{key}_{NAME}"


def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def fix(s):
    return s.replace("@@", NAME)


# ---------------------------------------------------------------- migration
def migration(m):
    lines = []
    for n, kind, arg in m["fields"]:
        if kind == "str":
            u = "->unique()" if m["unique"] == n else ""
            lines.append(f"            $table->string('{n}', {arg}){u};")
        elif kind == "fk":
            lines.append(f"            $table->foreignId('{n}')->constrained('{tbl(arg)}')->cascadeOnUpdate()->cascadeOnDelete();")
        elif kind == "time":
            lines.append(f"            $table->time('{n}');")
        elif kind == "dec":
            lines.append(f"            $table->decimal('{n}', 5, 2)->default(0);")
        elif kind == "text":
            lines.append(f"            $table->text('{n}')->nullable();")
    body = "\n".join(lines)
    return f"""<?php

use Illuminate\\Database\\Migrations\\Migration;
use Illuminate\\Database\\Schema\\Blueprint;
use Illuminate\\Support\\Facades\\Schema;

return new class extends Migration
{{
    public function up(): void
    {{
        Schema::create('{tbl(m["key"])}', function (Blueprint $table) {{
            $table->id();
{body}
            $table->timestamps();
        }});
    }}

    public function down(): void
    {{
        Schema::dropIfExists('{tbl(m["key"])}');
    }}
}};
"""


# --------------------------------------------------------------- controller
def controller(m):
    return f"""<?php

namespace App\\Http\\Controllers;

use Illuminate\\Support\\Facades\\DB;

class {m["cls"]}Controller{CAP} extends Controller
{{
    public function index()
    {{
        $data = {fix(m["query"])};

        return view('{m["key"]}_{NAME}', compact('data'));
    }}
}}
"""


# --------------------------------------------------------------------- view
def view(m):
    th = "".join(f"<th>{h}</th>" for h, _ in m["cols"])
    td = "".join(f"<td>{{{{ $row->{f} }}}}</td>" for _, f in m["cols"])
    return f"""@extends('layouts.app_{NAME}')

@section('title', '{m["title"]}')

@section('content')
    <h1>{m["title"]}</h1>

    <table border="1" cellspacing="0" cellpadding="2">
        <tr><th>No</th>{th}</tr>
        @foreach ($data as $row)
            <tr><td>{{{{ $loop->iteration }}}}</td>{td}</tr>
        @endforeach
    </table>
@endsection
"""


def layout():
    links = " | ".join(f'<a href="/{m["key"]}">{m["cls"]}</a>' for m in MODULES)
    return f"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>@yield('title', 'Aplikasi Akademik') - {CAP}</title>
</head>
<body>
    <p><a href="/">Home</a> | {links}</p>
    <hr>
    @yield('content')
</body>
</html>
"""


def home():
    items = "\n".join(f'        <li><a href="/{m["key"]}">{m["title"]}</a></li>' for m in MODULES)
    return f"""@extends('layouts.app_{NAME}')

@section('title', 'Home')

@section('content')
    <h1>Aplikasi Akademik - {CAP}</h1>
    <ul>
{items}
    </ul>
@endsection
"""


def routes():
    uses = "\n".join(f"use App\\Http\\Controllers\\{m['cls']}Controller{CAP};" for m in MODULES)
    rts = "\n".join(f"Route::get('/{m['key']}', [{m['cls']}Controller{CAP}::class, 'index']);" for m in MODULES)
    return f"""<?php

use Illuminate\\Support\\Facades\\Route;
{uses}

Route::get('/', function () {{
    return view('home_{NAME}');
}});

{rts}
"""


# ---------------------------------------------------------------------- sql
def q(v):
    return str(v) if isinstance(v, (int, float)) else "'" + str(v).replace("'", "''") + "'"


def sql_create(m):
    t = tbl(m["key"])
    cols = ["  `id` bigint unsigned NOT NULL AUTO_INCREMENT"]
    keys, fks = [], []
    for n, kind, arg in m["fields"]:
        if kind == "str":
            cols.append(f"  `{n}` varchar({arg}) NOT NULL")
            if m["unique"] == n:
                keys.append(f"  UNIQUE KEY `{t}_{n}_unique` (`{n}`)")
        elif kind == "fk":
            cols.append(f"  `{n}` bigint unsigned NOT NULL")
            fks.append(f"  CONSTRAINT `{t}_{n}_foreign` FOREIGN KEY (`{n}`) REFERENCES `{tbl(arg)}` (`id`) ON DELETE CASCADE ON UPDATE CASCADE")
        elif kind == "time":
            cols.append(f"  `{n}` time NOT NULL")
        elif kind == "dec":
            cols.append(f"  `{n}` decimal(5,2) NOT NULL DEFAULT 0.00")
        elif kind == "text":
            cols.append(f"  `{n}` text NULL")
    cols += ["  `created_at` timestamp NULL DEFAULT NULL", "  `updated_at` timestamp NULL DEFAULT NULL", "  PRIMARY KEY (`id`)"]
    body = ",\n".join(cols + keys + fks)
    return f"DROP TABLE IF EXISTS `{t}`;\nCREATE TABLE `{t}` (\n{body}\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;\n"


def sql_insert(m):
    t = tbl(m["key"])
    cols = ", ".join(f"`{c}`" for c in ["id"] + [f[0] for f in m["fields"]])
    vals = ",\n".join("  (" + ", ".join(q(v) for v in r) + ")" for r in m["rows"])
    return f"INSERT INTO `{t}` ({cols}) VALUES\n{vals};\n"


def sql_full():
    head = (f"-- Database UTS Pemrograman Framework - {CAP}\n"
            f"CREATE DATABASE IF NOT EXISTS `{DB}` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;\n"
            f"USE `{DB}`;\n\nSET FOREIGN_KEY_CHECKS=0;\n\n")
    drops = "".join(f"DROP TABLE IF EXISTS `{tbl(m['key'])}`;\n" for m in reversed(MODULES))
    creates = "\n".join(sql_create(m).split("\n", 1)[1] for m in MODULES)
    inserts = "\n".join(sql_insert(m) for m in MODULES)
    return head + drops + "\n" + creates + "\nSET FOREIGN_KEY_CHECKS=1;\n\n-- DATA\n" + inserts


def sql_data_only():
    return f"-- Data saja (jalankan SETELAH php artisan migrate)\nUSE `{DB}`;\n\n" + "\n".join(sql_insert(m) for m in MODULES)


# -------------------------------------------------------------------- setup
def setup_bat():
    return f"""@echo off
REM Jalankan dari folder ini (Laragon Terminal / CMD). Butuh: PHP 8.3+, Composer, MySQL aktif.
set NAMA={NAME}
set PROYEK=sekolah_%NAMA%

echo [1/6] Membuat project Laravel...
call composer create-project laravel/laravel %PROYEK%
if errorlevel 1 goto gagal

echo [2/6] Menyalin file migration, controller, view, routes...
xcopy /E /Y /I laravel_files %PROYEK%\\

cd %PROYEK%

echo [3/6] Mengatur file .env ke MySQL...
powershell -NoProfile -Command "$c=Get-Content .env -Raw; $c=$c -replace '(?m)^#?\\s*DB_CONNECTION=.*','DB_CONNECTION=mysql'; $c=$c -replace '(?m)^#?\\s*DB_HOST=.*','DB_HOST=127.0.0.1'; $c=$c -replace '(?m)^#?\\s*DB_PORT=.*','DB_PORT=3306'; $c=$c -replace '(?m)^#?\\s*DB_DATABASE=.*','DB_DATABASE={DB}'; $c=$c -replace '(?m)^#?\\s*DB_USERNAME=.*','DB_USERNAME=root'; $c=$c -replace '(?m)^#?\\s*DB_PASSWORD=.*','DB_PASSWORD='; Set-Content .env $c"

echo [4/6] Membuat database {DB}...
mysql -u root -e "CREATE DATABASE IF NOT EXISTS {DB} DEFAULT CHARACTER SET utf8mb4"
if errorlevel 1 goto gagal

echo [5/6] Menjalankan migration...
call php artisan migrate --force
if errorlevel 1 goto gagal

echo [6/6] Mengisi data contoh...
mysql -u root {DB} < ..\\data_saja_{NAME}.sql
if errorlevel 1 goto gagal

echo Selesai! Buka http://localhost:8000
call php artisan serve
goto fin

:gagal
echo Terjadi kesalahan, baca pesan di atas.
:fin
pause
"""


def readme():
    mods = "\n".join(f"| /{m['key']} | {m['cls']}Controller{CAP} | t_{m['key']}_{NAME} | {m['key']}_{NAME}.blade.php |" for m in MODULES)
    return f"""# UTS Pemrograman Framework - Laravel ({CAP})

Database : `{DB}`  |  Tabel : `t_<modul>_{NAME}`

## Isi paket
- `laravel_files/` : migration, controller, view, layout, routes/web.php (ditimpa ke project Laravel)
- `{DB}.sql` : database + tabel + data (import langsung lewat phpMyAdmin/HeidiSQL)
- `data_saja_{NAME}.sql` : data saja (dipakai setelah `php artisan migrate`)
- `setup.bat` : otomatis semua langkah di bawah
- `generate.py` : ganti inisial nama -> `python generate.py namaanda`

## Cara A - otomatis (Laragon)
1. Nyalakan Apache + MySQL di Laragon, buka Terminal.
2. Masuk ke folder ini, jalankan `setup.bat`.
3. Buka http://localhost:8000

## Cara B - manual
```
composer create-project laravel/laravel sekolah_{NAME}
```
Salin isi `laravel_files/` ke folder project (timpa). Edit `.env`:
```
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE={DB}
DB_USERNAME=root
DB_PASSWORD=
```
Lalu pilih salah satu:
- **Migration**: buat database `{DB}` -> `php artisan migrate` -> import `data_saja_{NAME}.sql`
- **Tanpa migration**: import `{DB}.sql` saja

```
php artisan serve
```

## Perintah artisan yang setara (sesuai soal no. 3, 4, 7)
```
{chr(10).join(f"php artisan make:migration create_table_{m['key']}_{NAME} --create=t_{m['key']}_{NAME}" for m in MODULES)}
{chr(10).join(f"php artisan make:controller {m['cls']}Controller{CAP}" for m in MODULES)}
```

## Route
| URL | Controller | Tabel | View |
|---|---|---|---|
{mods}
| / | (closure) | - | home_{NAME}.blade.php |

/pelajaran = Gambar A, /siswa = Gambar B pada soal.
"""


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    for i, m in enumerate(MODULES, start=1):
        write(f"laravel_files/database/migrations/{STAMP}{i:06d}_create_table_{m['key']}_{NAME}.php", migration(m))
        write(f"laravel_files/app/Http/Controllers/{m['cls']}Controller{CAP}.php", controller(m))
        write(f"laravel_files/resources/views/{m['key']}_{NAME}.blade.php", view(m))
    write(f"laravel_files/resources/views/layouts/app_{NAME}.blade.php", layout())
    write(f"laravel_files/resources/views/home_{NAME}.blade.php", home())
    write("laravel_files/routes/web.php", routes())
    write(f"{DB}.sql", sql_full())
    write(f"data_saja_{NAME}.sql", sql_data_only())
    write("setup.bat", setup_bat().replace("\n", "\r\n"))
    write("README.md", readme())
    shutil.copy(os.path.abspath(__file__), os.path.join(OUT, "generate.py"))
    shutil.make_archive(OUT, "zip", ".", OUT)
    print("OK ->", OUT, "dan", OUT + ".zip")


if __name__ == "__main__":
    main()
