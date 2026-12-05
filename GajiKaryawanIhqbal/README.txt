APLIKASI PERHITUNGAN GAJI KARYAWAN - UTS Pemrograman Mobile
Peserta: Ihqbal

Struktur file (sesuai ketentuan no. 4, ada nama peserta):
  Activity : MainActivityIhqbal, GajiActivityIhqbal, PetunjukActivityIhqbal, TentangActivityIhqbal
  Layout   : activity_main_ihqbal.xml, activity_gaji_ihqbal.xml, activity_petunjuk_ihqbal.xml, activity_tentang_ihqbal.xml

Rumus:
  Tunjangan Makan     = Hari Kerja x 10.000
  Tunjangan Transport = Hari Kerja x 5.000
  Gaji Kotor          = Gaji Pokok + Tunj. Jabatan + Tunj. Makan + Tunj. Transport
  Pajak               = 10% x Gaji Kotor
  Gaji Bersih         = Gaji Kotor - Pajak

Cara pakai: buka folder ini di Android Studio Chipmunk 2021.3.1 (File > Open), tunggu Gradle sync, lalu Run.
