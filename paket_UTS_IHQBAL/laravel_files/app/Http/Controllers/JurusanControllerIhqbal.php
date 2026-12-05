<?php

namespace App\Http\Controllers;

use Illuminate\Support\Facades\DB;

class JurusanControllerIhqbal extends Controller
{
    public function index()
    {
        $data = DB::table('t_jurusan_ihqbal')->orderBy('id')->get();

        return view('jurusan_ihqbal', compact('data'));
    }
}
