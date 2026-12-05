<?php

namespace App\Http\Controllers;

use Illuminate\Support\Facades\DB;

class SiswaControllerIhqbal extends Controller
{
    public function index()
    {
        $data = DB::table('t_siswa_ihqbal')->orderBy('nis')->get();

        return view('siswa_ihqbal', compact('data'));
    }
}
