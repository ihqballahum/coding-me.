@extends('reports.pdf.layout')

@section('content')
    <table class="data-table">
        <thead>
            <tr>
                <th style="width: 12%">Kode Akun</th>
                <th style="width: 28%">Nama Akun</th>
                <th style="width: 15%">Tipe</th>
                <th style="width: 15%">Saldo Normal</th>
                <th style="width: 15%" class="text-end">Debit</th>
                <th style="width: 15%" class="text-end">Kredit</th>
            </tr>
        </thead>
        <tbody>
            @php
                $totalDebit = 0;
                $totalKredit = 0;
            @endphp

            @forelse ($data as $d)
                <tr>
                    <td>{{ $d['code'] }}</td>
                    <td>{{ $d['name'] }}</td>
                    <td>{{ $d['type'] }}</td>
                    <td>{{ $d['normal_balance'] }}</td>
                    <td class="text-end">{{ number_format($d['debit'], 0, ',', '.') }}</td>
                    <td class="text-end">{{ number_format($d['credit'], 0, ',', '.') }}</td>
                </tr>
                @php
                    $totalDebit += $d['debit'];
                    $totalKredit += $d['credit'];
                @endphp
            @empty
                <tr>
                    <td colspan="6" class="text-center">Tidak ada data akun pada periode ini.</td>
                </tr>
            @endforelse

            <tr class="row-total">
                <td colspan="4" class="text-end">Total</td>
                <td class="text-end">{{ number_format($totalDebit, 0, ',', '.') }}</td>
                <td class="text-end">{{ number_format($totalKredit, 0, ',', '.') }}</td>
            </tr>
        </tbody>
    </table>
@endsection
