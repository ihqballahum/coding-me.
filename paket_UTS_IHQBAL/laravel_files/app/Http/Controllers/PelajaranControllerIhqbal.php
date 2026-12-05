<?php

namespace App\Http\Controllers;

use Illuminate\Support\Facades\DB;

class PelajaranControllerIhqbal extends Controller
{
    public function index()
    {
        $data = DB::table('t_pelajaran_ihqbal')->orderBy('id')->get();

        return view('pelajaran_ihqbal', compact('data'));
    }
}
