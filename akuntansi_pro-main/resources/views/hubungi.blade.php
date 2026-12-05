@extends('layouts.app')

@section('title', 'Hubungi Kami - Dinas Pariwisata')

@section('content')
<style>
    .contact-container {
        max-width: 600px;
        margin: 50px auto;
        padding: 40px;
        background: #ffffff;
        border-radius: 12px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    }
    .contact-header {
        text-align: center;
        margin-bottom: 30px;
        color: #2C3E50;
    }
    .form-group {
        margin-bottom: 20px;
    }
    .form-group label {
        display: block;
        margin-bottom: 8px;
        font-weight: 600;
        color: #34495E;
    }
    .form-control {
        width: 100%;
        padding: 12px;
        border: 1px solid #ddd;
        border-radius: 6px;
        font-size: 16px;
        box-sizing: border-box; /* Penting agar padding tidak merusak lebar */
    }
    .btn-submit {
        width: 100%;
        padding: 12px;
        background-color: #27AE60;
        color: white;
        border: none;
        border-radius: 6px;
        font-size: 16px;
        font-weight: bold;
        cursor: pointer;
        transition: background 0.3s;
    }
    .btn-submit:hover {
        background-color: #219150;
    }
</style>

<div class="container">
    <div class="contact-container">
        <div class="contact-header">
            <h1>Hubungi Kami</h1>
            <p>Kami siap membantu pertanyaan seputar pariwisata daerah Anda.</p>
        </div>

        <form action="" method="POST">
            @csrf
            <div class="form-group">
                <label for="nama">Nama Lengkap</label>
                <input type="text" id="nama" name="nama" class="form-control" placeholder="Masukkan nama Anda" required>
            </div>
            
            <div class="form-group">
                <label for="email">Alamat Email</label>
                <input type="email" id="email" name="email" class="form-control" placeholder="contoh@email.com" required>
            </div>

            <div class="form-group">
                <label for="pesan">Pesan Anda</label>
                <textarea id="pesan" name="pesan" class="form-control" rows="5" placeholder="Tuliskan pertanyaan atau saran Anda"></textarea>
            </div>

            <button type="submit" class="btn-submit">Kirim Pesan</button>
        </form>
    </div>
</div>
@endsection