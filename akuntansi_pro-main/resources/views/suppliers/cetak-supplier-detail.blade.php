<!DOCTYPE html>
<html>

<head>
    <meta charset="utf-8">

    <style>
        body{
            font-family: DejaVu Sans;
            font-size:12px;
        }

        table{
            width:100%;
            border-collapse:collapse;
        }

        td{
            padding:8px;
        }

        .judul{
            text-align:center;
            font-size:20px;
            margin-bottom:20px;
            font-weight:bold;
        }
    </style>

</head>

<body>

<div class="judul">
    DATA SUPPLIER
</div>

<table border="1">

    <tr>
        <td width="180">ID Supplier</td>
        <td>{{ $supplier->id }}</td>
    </tr>

    <tr>
        <td>Nama Supplier</td>
        <td>{{ $supplier->nama }}</td>
    </tr>

    <tr>
        <td>Alamat</td>
        <td>{{ $supplier->alamat }}</td>
    </tr>

    <tr>
        <td>Handphone</td>
        <td>{{ $supplier->handphone }}</td>
    </tr>

</table>

<br><br>

<table width="100%" border="0">
    <tr>
        <td></td>
        <td align="center" width="250">
            {{ date('d F Y') }}<br><br><br><br><br>
            ______________________
        </td>
    </tr>
</table>

</body>
</html>