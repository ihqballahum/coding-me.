@extends('reports.pdf.layout')

@section('content')
    <table class="summary-table">
        <tr>
            <th>Modal Awal</th>
            <td class="text-end">{{ number_format($modalAwal, 0, ',', '.') }}</td>
        </tr>
        <tr>
            <th>+ Laba Bersih</th>
            <td class="text-end">{{ number_format($labaBersih, 0, ',', '.') }}</td>
        </tr>
        <tr>
            <th>- Prive</th>
            <td class="text-end">{{ number_format($prive, 0, ',', '.') }}</td>
        </tr>
        <tr class="row-highlight">
            <th>Modal Akhir</th>
            <td class="text-end fw-bold">{{ number_format($modalAkhir, 0, ',', '.') }}</td>
        </tr>
    </table>
@endsection
