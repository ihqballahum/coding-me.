<!DOCTYPE html>
<html>

<head>
    <meta charset="utf-8">
    <title>Daftar Supplier</title>

    <style>

        body{
            font-family: DejaVu Sans;
            font-size:12px;
        }

        h2{
            text-align:center;
            margin-bottom:5px;
        }

        table{
            width:100%;
            border-collapse:collapse;
            margin-top:15px;
        }

        table,th,td{
            border:1px solid #000;
        }

        th{
            background:#f2f2f2;
            text-align:center;
            padding:6px;
        }

        td{
            padding:5px;
        }

    </style>

</head>

<body>

<h2>DAFTAR SUPPLIER</h2>

<table>

    <thead>

        <tr>
            <th width="40">No</th>
            <th>Nama Supplier</th>
            <th>Alamat</th>
            <th>Handphone</th>
        </tr>

    </thead>

    <tbody>

    @foreach($suppliers as $supplier)

        <tr>

            <td align="center">{{ $loop->iteration }}</td>
            <td>{{ $supplier->nama }}</td>
            <td>{{ $supplier->alamat }}</td>
            <td>{{ $supplier->handphone }}</td>
        </tr>
    @endforeach
    </tbody>

</table>

</body>
</html>