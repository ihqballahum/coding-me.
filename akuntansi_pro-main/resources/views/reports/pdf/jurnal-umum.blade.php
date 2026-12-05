@extends('reports.pdf.layout')

@section('content')
    <table class="data-table">
        <thead>
            <tr>
                <th style="width: 9%">Tanggal</th>
                <th style="width: 12%">No Transaksi</th>
                <th style="width: 25%">Keterangan</th>
                <th style="width: 24%">Akun</th>
                <th style="width: 15%" class="text-end">Debet</th>
                <th style="width: 15%" class="text-end">Kredit</th>
            </tr>
        </thead>
        <tbody>
            @php
                $grandTotalDebit = 0;
                $grandTotalKredit = 0;
            @endphp

            @forelse ($journals as $journal)
                @foreach ($journal->details as $index => $detail)
                    <tr>
                        <td>{{ $index == 0 ? \Carbon\Carbon::parse($journal->date)->format('d-m-Y') : '' }}</td>
                        <td>{{ $index == 0 ? $journal->transaction_code : '' }}</td>
                        <td>{{ $index == 0 ? $journal->description : '' }}</td>
                        <td>{{ $detail->account->name }}</td>
                        <td class="text-end">{{ $detail->debit ? number_format($detail->debit, 2, ',', '.') : '' }}</td>
                        <td class="text-end">{{ $detail->credit ? number_format($detail->credit, 2, ',', '.') : '' }}</td>
                    </tr>
                    @php
                        $grandTotalDebit += $detail->debit;
                        $grandTotalKredit += $detail->credit;
                    @endphp
                @endforeach
            @empty
                <tr>
                    <td colspan="6" class="text-center">Tidak ada data jurnal pada periode ini.</td>
                </tr>
            @endforelse

            <tr class="row-total">
                <td colspan="4" class="text-end">Total Keseluruhan</td>
                <td class="text-end">{{ number_format($grandTotalDebit, 2, ',', '.') }}</td>
                <td class="text-end">{{ number_format($grandTotalKredit, 2, ',', '.') }}</td>
            </tr>
        </tbody>
    </table>
@endsection
