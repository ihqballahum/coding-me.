@extends('reports.pdf.layout')

@section('content')
    <table class="summary-table">
        <tr>
            <th>Kas Awal</th>
            <td class="text-end">{{ number_format($kasAwal, 0, ',', '.') }}</td>
        </tr>
        <tr>
            <th>+ Laba Bersih</th>
            <td class="text-end">{{ number_format($labaBersih, 0, ',', '.') }}</td>
        </tr>
        <tr>
            <th>+ Penyesuaian</th>
            <td class="text-end">{{ number_format($penyesuaian, 0, ',', '.') }}</td>
        </tr>
        <tr class="row-highlight">
            <th>Kas Akhir</th>
            <td class="text-end fw-bold">{{ number_format($saldoKas, 0, ',', '.') }}</td>
        </tr>
    </table>
@endsection
