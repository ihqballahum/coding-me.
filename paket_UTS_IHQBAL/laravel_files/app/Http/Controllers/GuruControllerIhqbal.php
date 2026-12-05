<?php

namespace App\Http\Controllers;

use Illuminate\Support\Facades\DB;

class GuruControllerIhqbal extends Controller
{
    public function index()
    {
        $data = DB::table('t_guru_ihqbal')->orderBy('nip')->get();

        return view('guru_ihqbal', compact('data'));
    }
}
