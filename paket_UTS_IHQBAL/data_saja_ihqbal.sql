-- Data saja (jalankan SETELAH php artisan migrate)
USE `db_sekolah_ihqbal`;

INSERT INTO `t_jurusan_ihqbal` (`id`, `kode_jurusan`, `nama_jurusan`) VALUES
  (1, 'JR-01', 'Teknik Komputer Jaringan'),
  (2, 'JR-02', 'Rekayasa Perangkat Lunak'),
  (3, 'JR-03', 'Multimedia');

INSERT INTO `t_guru_ihqbal` (`id`, `nip`, `nama_guru`, `jenis_kelamin`) VALUES
  (1, '198001', 'Herianto, M.Kom', 'L'),
  (2, '198502', 'Siti Aminah, S.Pd', 'P'),
  (3, '199003', 'Ahmad Fauzi, S.Pd', 'L'),
  (4, '198804', 'Rina Marlina, S.Kom', 'P');

INSERT INTO `t_siswa_ihqbal` (`id`, `nis`, `nama_siswa`, `jenis_kelamin`, `jurusan_id`) VALUES
  (1, '101', 'Roni Satria', 'L', 1),
  (2, '102', 'Budiman Halim', 'L', 2),
  (3, '103', 'Syafrizal', 'L', 2),
  (4, '104', 'Juniwong', 'L', 3);

INSERT INTO `t_pelajaran_ihqbal` (`id`, `kode_pelajaran`, `nama_pelajaran`) VALUES
  (1, 'PL-1', 'Matematika'),
  (2, 'PL-2', 'Bahasa Inggris'),
  (3, 'PL-3', 'Bahasa Indonesia'),
  (4, 'PL-4', 'Pancasila'),
  (5, 'PL-5', 'Fisika');

INSERT INTO `t_kurikulum_ihqbal` (`id`, `kode_kurikulum`, `nama_kurikulum`, `tahun`, `keterangan`) VALUES
  (1, 'KUR-01', 'Kurikulum 2013', '2013', 'Kurikulum berbasis kompetensi'),
  (2, 'KUR-02', 'Kurikulum Merdeka', '2022', 'Pembelajaran berbasis projek');

INSERT INTO `t_kelas_ihqbal` (`id`, `kode_kelas`, `nama_kelas`, `jurusan_id`, `guru_id`, `kurikulum_id`) VALUES
  (1, 'KLS-X1', 'X RPL 1', 2, 2, 2),
  (2, 'KLS-X2', 'X TKJ 1', 1, 3, 2),
  (3, 'KLS-XI1', 'XI MM 1', 3, 4, 1);

INSERT INTO `t_jadwal_ihqbal` (`id`, `kelas_id`, `pelajaran_id`, `guru_id`, `hari`, `jam_mulai`, `jam_selesai`) VALUES
  (1, 1, 1, 1, 'Senin', '07:30:00', '09:00:00'),
  (2, 1, 2, 2, 'Senin', '09:15:00', '10:45:00'),
  (3, 2, 5, 3, 'Selasa', '07:30:00', '09:00:00'),
  (4, 3, 3, 4, 'Rabu', '10:00:00', '11:30:00'),
  (5, 2, 4, 2, 'Kamis', '08:00:00', '09:30:00');

INSERT INTO `t_nilai_ihqbal` (`id`, `siswa_id`, `pelajaran_id`, `tugas`, `uts`, `uas`, `semester`) VALUES
  (1, 1, 1, 80, 75, 85, 'Ganjil'),
  (2, 1, 2, 78, 80, 82, 'Ganjil'),
  (3, 2, 1, 90, 85, 88, 'Ganjil'),
  (4, 3, 5, 70, 65, 75, 'Ganjil'),
  (5, 4, 3, 85, 90, 92, 'Ganjil');
