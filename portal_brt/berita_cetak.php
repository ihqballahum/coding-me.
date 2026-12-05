<?php
// Halaman cetak berita -> pilih "Save as PDF" / "Simpan sebagai PDF" pada dialog cetak browser.
require __DIR__ . '/includes/bootstrap.php';

$id = isset($_GET['id']) ? (int) $_GET['id'] : 0;

// Admin yang sudah login boleh mencetak berita draft juga; pengunjung hanya yang publish.
$syarat = user() ? '' : " AND b.status = 'publish'";
$b = q("SELECT b.*, k.nama AS kategori, u.nama AS penulis
        FROM berita b JOIN kategori k ON k.id = b.kategori_id LEFT JOIN users u ON u.id = b.penulis_id
        WHERE b.id = ?" . $syarat, array($id))->fetch();

if ( ! $b) {
    http_response_code(404);
    exit('Berita tidak ditemukan.');
}
$nama_file = slugify($b['judul']);
?>
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<title><?= e($nama_file) ?></title>
<style>
	@page { size: A4; margin: 18mm 16mm; }
	* { box-sizing: border-box; }
	body { font-family: Georgia, "Times New Roman", serif; color: #111; line-height: 1.6; font-size: 12pt; margin: 0; }
	.bar { background: #3c8dbc; color: #fff; padding: 10px 16px; font-family: Arial, sans-serif; font-size: 14px; }
	.bar button, .bar a { background: #fff; color: #3c8dbc; border: 0; padding: 6px 14px; margin-right: 8px; cursor: pointer; text-decoration: none; font-size: 13px; border-radius: 3px; }
	.dokumen { max-width: 820px; margin: 0 auto; padding: 20px 16px; }
	.situs { font-family: Arial, sans-serif; font-size: 10pt; color: #666; border-bottom: 2px solid #3c8dbc; padding-bottom: 6px; margin-bottom: 16px; }
	h1 { font-size: 22pt; line-height: 1.25; margin: 0 0 8px; }
	.meta { font-family: Arial, sans-serif; font-size: 10pt; color: #666; margin-bottom: 14px; }
	.foto { width: 100%; max-height: 380px; object-fit: cover; margin-bottom: 14px; }
	.isi img { max-width: 100%; height: auto; }
	.isi table { border-collapse: collapse; max-width: 100%; }
	.isi td, .isi th { border: 1px solid #999; padding: 4px 8px; }
	.isi p { orphans: 3; widows: 3; }
	.kaki { font-family: Arial, sans-serif; font-size: 9pt; color: #888; border-top: 1px solid #ccc; margin-top: 24px; padding-top: 6px; }
	@media print { .bar { display: none; } .dokumen { padding: 0; max-width: none; } }
</style>
</head>
<body>
<div class="bar">
	<button onclick="window.print()">Cetak / Simpan PDF</button>
	<a href="javascript:history.back()">Kembali</a>
	Pada dialog cetak, pilih tujuan <b>Save as PDF</b>.
</div>
<div class="dokumen">
	<div class="situs"><?= e(SITE_NAME) ?></div>
	<h1><?= e($b['judul']) ?></h1>
	<div class="meta">
		<?= e($b['kategori']) ?> &middot; <?= e(tgl($b['tanggal'], true)) ?>
		<?php if ($b['penulis']): ?>&middot; <?= e($b['penulis']) ?><?php endif; ?>
	</div>
	<?php if ($b['foto']): ?><img class="foto" src="<?= e(foto_url('berita', $b['foto'])) ?>" alt=""><?php endif; ?>
	<div class="isi"><?= $b['isi'] ?></div>
	<div class="kaki">Dicetak dari <?= e(SITE_NAME) ?> pada <?= e(tgl(date('Y-m-d H:i:s'), true)) ?></div>
</div>
<script>
	window.addEventListener('load', function () {
		if (location.search.indexOf('auto=1') !== -1) { setTimeout(function () { window.print(); }, 400); }
	});
</script>
</body>
</html>
