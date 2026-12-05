<?php

namespace App\Http\Controllers;

use Illuminate\Support\Facades\DB;

class KelasControllerIhqbal extends Controller
{
    public function index()
    {
        $data = DB::table('t_kelas_ihqbal as k')
            ->leftJoin('t_jurusan_ihqbal as j', 'j.id', '=', 'k.jurusan_id')
            ->leftJoin('t_guru_ihqbal as g', 'g.id', '=', 'k.guru_id')
            ->leftJoin('t_kurikulum_ihqbal as r', 'r.id', '=', 'k.kurikulum_id')
            ->select('k.kode_kelas', 'k.nama_kelas', 'j.nama_jurusan', 'g.nama_guru as wali_kelas', 'r.nama_kurikulum')
            ->orderBy('k.id')->get();

        return view('kelas_ihqbal', compact('data'));
    }
}
