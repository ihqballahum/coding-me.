<?php

namespace App\Http\Controllers;

use Illuminate\Support\Facades\DB;

class KurikulumControllerIhqbal extends Controller
{
    public function index()
    {
        $data = DB::table('t_kurikulum_ihqbal')->orderBy('id')->get();

        return view('kurikulum_ihqbal', compact('data'));
    }
}
