@extends('layouts.app') {{-- Asumsikan Anda memiliki master layout --}}

@section('title', 'Tentang Kami - Dinas Pariwisata')

@section('content')
<style>
    .about-hero {
        background: linear-gradient(rgba(39, 174, 96, 0.8), rgba(41, 128, 185, 0.8)), url('https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=1920&q=80');
        background-size: cover;
        padding: 100px 20px;
        color: white;
        text-align: center;
    }
    .section-padding { padding: 80px 20px; }
    .team-card { text-align: center; margin-bottom: 30px; }
    .team-img { width: 150px; height: 150px; border-radius: 50%; object-fit: cover; margin-bottom: 15px; }
</style>

<div class="about-hero">
    <div class="container">
        <h1>Tentang Dinas Pariwisata</h1>
        <p>Mendedikasikan diri untuk mempromosikan keindahan dan kekayaan budaya daerah kita ke mata dunia.</p>
    </div>
</div>

<div class="container section-padding">
    <div class="row">
        <div class="col-md-6">
            <h2>Visi Kami</h2>
            <p>Menjadikan daerah kita sebagai destinasi pariwisata unggulan yang berkelanjutan, berbudaya, dan memberikan dampak ekonomi bagi masyarakat lokal.</p>
        </div>
        <div class="col-md-6">
            <h2>Misi Kami</h2>
            <ul>
                <li>Mengembangkan infrastruktur pariwisata yang ramah lingkungan.</li>
                <li>Melestarikan warisan budaya dan kearifan lokal.</li>
                <li>Meningkatkan kualitas pelayanan bagi wisatawan domestik dan mancanegara.</li>
            </ul>
        </div>
    </div>
</div>

<div class="container section-padding" style="background-color: #f9f9f9; border-radius: 15px;">
    <h2 class="text-center mb-5">Kepemimpinan Kami</h2>
    <div class="row">
        <div class="col-md-4 team-card">
            <img src="https://via.placeholder.com/150" alt="Kepala Dinas" class="team-img">
            <h4>Budi Santoso</h4>
            <p>Kepala Dinas Pariwisata</p>
        </div>
        <div class="col-md-4 team-card">
            <img src="https://via.placeholder.com/150" alt="Sekretaris" class="team-img">
            <h4>Siti Aminah</h4>
            <p>Sekretaris Dinas</p>
        </div>
        <div class="col-md-4 team-card">
            <img src="https://via.placeholder.com/150" alt="Kabid Pemasaran" class="team-img">
            <h4>Andi Wijaya</h4>
            <p>Kabid Pemasaran Wisata</p>
        </div>
    </div>
</div>
@endsection