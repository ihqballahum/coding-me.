@extends('reports.pdf.layout')

@section('content')
    <table class="summary-table">
        <tr>
            <th>Pendapatan</th>
            <td class="text-end">{{ number_format($pendapatan, 0, ',', '.') }}</td>
        </tr>
        <tr>
            <th>Beban</th>
            <td class="text-end">{{ number_format($beban, 0, ',', '.') }}</td>
        </tr>
        <tr class="row-highlight">
            <th>Laba Bersih</th>
            <td class="text-end fw-bold">{{ number_format($labaBersih, 0, ',', '.') }}</td>
        </tr>
    </table>
@endsection
