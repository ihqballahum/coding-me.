<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>{{ $title }}</title>
    <style>
        @page {
            margin: 90px 30px 60px 30px;
        }

        body {
            font-family: 'Helvetica', Arial, sans-serif;
            font-size: 11px;
            color: #212529;
        }

        header {
            position: fixed;
            top: -70px;
            left: 0;
            right: 0;
            height: 70px;
            text-align: center;
            border-bottom: 2px solid #343a40;
            padding-bottom: 6px;
        }

        header .company-name {
            font-size: 16px;
            font-weight: bold;
            text-transform: uppercase;
            margin: 0;
        }

        header .report-title {
            font-size: 13px;
            font-weight: bold;
            margin: 2px 0 0 0;
        }

        header .report-period {
            font-size: 10px;
            color: #495057;
            margin: 2px 0 0 0;
        }

        footer {
            position: fixed;
            bottom: -50px;
            left: 0;
            right: 0;
            height: 40px;
            font-size: 9px;
            color: #6c757d;
            border-top: 1px solid #ced4da;
            padding-top: 4px;
        }

        footer .footer-left {
            float: left;
        }

        footer .footer-right {
            float: right;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 8px;
        }

        table.data-table th,
        table.data-table td {
            border: 1px solid #adb5bd;
            padding: 5px 6px;
        }

        table.data-table thead th {
            background-color: #343a40;
            color: #ffffff;
            font-size: 10.5px;
            text-align: left;
        }

        table.summary-table th,
        table.summary-table td {
            border: 1px solid #adb5bd;
            padding: 7px 10px;
        }

        table.summary-table th {
            background-color: #f1f3f5;
            text-align: left;
            width: 60%;
        }

        .text-end {
            text-align: right;
        }

        .text-center {
            text-align: center;
        }

        .fw-bold {
            font-weight: bold;
        }

        .row-total {
            background-color: #e9ecef;
            font-weight: bold;
        }

        .row-highlight {
            background-color: #d1ecf1;
            font-weight: bold;
        }

        .section-label {
            background-color: #dee2e6;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <header>
        <p class="company-name">{{ config('app.name', 'Akuntansi Pro') }}</p>
        <p class="report-title">{{ $title }}</p>
        <p class="report-period">
            @if(!empty($start) && !empty($end))
                Periode: {{ \Carbon\Carbon::parse($start)->translatedFormat('d F Y') }}
                s/d {{ \Carbon\Carbon::parse($end)->translatedFormat('d F Y') }}
            @else
                Seluruh Periode
            @endif
        </p>
    </header>

    <footer>
        <span class="footer-left">Dicetak pada: {{ \Carbon\Carbon::now()->translatedFormat('d F Y, H:i') }} WIB</span>
        <span class="footer-right">{{ config('app.name', 'Akuntansi Pro') }}</span>
    </footer>

    <main>
        @yield('content')
    </main>
</body>
</html>
