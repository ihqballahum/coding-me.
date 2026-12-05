<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>@yield('title', 'Aplikasi Akademik') - Ihqbal</title>
</head>
<body>
    <p><a href="/">Home</a> | <a href="/jurusan">Jurusan</a> | <a href="/guru">Guru</a> | <a href="/siswa">Siswa</a> | <a href="/pelajaran">Pelajaran</a> | <a href="/kurikulum">Kurikulum</a> | <a href="/kelas">Kelas</a> | <a href="/jadwal">Jadwal</a> | <a href="/nilai">Nilai</a></p>
    <hr>
    @yield('content')
</body>
</html>
