<?php

use Illuminate\Support\Facades\Route;
use App\Http\Controllers\JurusanControllerIhqbal;
use App\Http\Controllers\GuruControllerIhqbal;
use App\Http\Controllers\SiswaControllerIhqbal;
use App\Http\Controllers\PelajaranControllerIhqbal;
use App\Http\Controllers\KurikulumControllerIhqbal;
use App\Http\Controllers\KelasControllerIhqbal;
use App\Http\Controllers\JadwalControllerIhqbal;
use App\Http\Controllers\NilaiControllerIhqbal;

Route::get('/', function () {
    return view('home_ihqbal');
});

Route::get('/jurusan', [JurusanControllerIhqbal::class, 'index']);
Route::get('/guru', [GuruControllerIhqbal::class, 'index']);
Route::get('/siswa', [SiswaControllerIhqbal::class, 'index']);
Route::get('/pelajaran', [PelajaranControllerIhqbal::class, 'index']);
Route::get('/kurikulum', [KurikulumControllerIhqbal::class, 'index']);
Route::get('/kelas', [KelasControllerIhqbal::class, 'index']);
Route::get('/jadwal', [JadwalControllerIhqbal::class, 'index']);
Route::get('/nilai', [NilaiControllerIhqbal::class, 'index']);
