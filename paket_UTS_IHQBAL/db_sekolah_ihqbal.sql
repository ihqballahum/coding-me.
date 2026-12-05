-- Database UTS Pemrograman Framework - Ihqbal
CREATE DATABASE IF NOT EXISTS `db_sekolah_ihqbal` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `db_sekolah_ihqbal`;

SET FOREIGN_KEY_CHECKS=0;

DROP TABLE IF EXISTS `t_nilai_ihqbal`;
DROP TABLE IF EXISTS `t_jadwal_ihqbal`;
DROP TABLE IF EXISTS `t_kelas_ihqbal`;
DROP TABLE IF EXISTS `t_kurikulum_ihqbal`;
DROP TABLE IF EXISTS `t_pelajaran_ihqbal`;
DROP TABLE IF EXISTS `t_siswa_ihqbal`;
DROP TABLE IF EXISTS `t_guru_ihqbal`;
DROP TABLE IF EXISTS `t_jurusan_ihqbal`;

CREATE TABLE `t_jurusan_ihqbal` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `kode_jurusan` varchar(20) NOT NULL,
  `nama_jurusan` varchar(100) NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `t_jurusan_ihqbal_kode_jurusan_unique` (`kode_jurusan`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `t_guru_ihqbal` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `nip` varchar(20) NOT NULL,
  `nama_guru` varchar(100) NOT NULL,
  `jenis_kelamin` varchar(1) NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `t_guru_ihqbal_nip_unique` (`nip`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `t_siswa_ihqbal` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `nis` varchar(20) NOT NULL,
  `nama_siswa` varchar(100) NOT NULL,
  `jenis_kelamin` varchar(1) NOT NULL,
  `jurusan_id` bigint unsigned NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `t_siswa_ihqbal_nis_unique` (`nis`),
  CONSTRAINT `t_siswa_ihqbal_jurusan_id_foreign` FOREIGN KEY (`jurusan_id`) REFERENCES `t_jurusan_ihqbal` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `t_pelajaran_ihqbal` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `kode_pelajaran` varchar(20) NOT NULL,
  `nama_pelajaran` varchar(100) NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `t_pelajaran_ihqbal_kode_pelajaran_unique` (`kode_pelajaran`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `t_kurikulum_ihqbal` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `kode_kurikulum` varchar(20) NOT NULL,
  `nama_kurikulum` varchar(100) NOT NULL,
  `tahun` varchar(4) NOT NULL,
  `keterangan` text NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `t_kurikulum_ihqbal_kode_kurikulum_unique` (`kode_kurikulum`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `t_kelas_ihqbal` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `kode_kelas` varchar(20) NOT NULL,
  `nama_kelas` varchar(50) NOT NULL,
  `jurusan_id` bigint unsigned NOT NULL,
  `guru_id` bigint unsigned NOT NULL,
  `kurikulum_id` bigint unsigned NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `t_kelas_ihqbal_kode_kelas_unique` (`kode_kelas`),
  CONSTRAINT `t_kelas_ihqbal_jurusan_id_foreign` FOREIGN KEY (`jurusan_id`) REFERENCES `t_jurusan_ihqbal` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `t_kelas_ihqbal_guru_id_foreign` FOREIGN KEY (`guru_id`) REFERENCES `t_guru_ihqbal` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `t_kelas_ihqbal_kurikulum_id_foreign` FOREIGN KEY (`kurikulum_id`) REFERENCES `t_kurikulum_ihqbal` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `t_jadwal_ihqbal` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `kelas_id` bigint unsigned NOT NULL,
  `pelajaran_id` bigint unsigned NOT NULL,
  `guru_id` bigint unsigned NOT NULL,
  `hari` varchar(10) NOT NULL,
  `jam_mulai` time NOT NULL,
  `jam_selesai` time NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  CONSTRAINT `t_jadwal_ihqbal_kelas_id_foreign` FOREIGN KEY (`kelas_id`) REFERENCES `t_kelas_ihqbal` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `t_jadwal_ihqbal_pelajaran_id_foreign` FOREIGN KEY (`pelajaran_id`) REFERENCES `t_pelajaran_ihqbal` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `t_jadwal_ihqbal_guru_id_foreign` FOREIGN KEY (`guru_id`) REFERENCES `t_guru_ihqbal` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `t_nilai_ihqbal` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `siswa_id` bigint unsigned NOT NULL,
  `pelajaran_id` bigint unsigned NOT NULL,
  `tugas` decimal(5,2) NOT NULL DEFAULT 0.00,
  `uts` decimal(5,2) NOT NULL DEFAULT 0.00,
  `uas` decimal(5,2) NOT NULL DEFAULT 0.00,
  `semester` varchar(10) NOT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  CONSTRAINT `t_nilai_ihqbal_siswa_id_foreign` FOREIGN KEY (`siswa_id`) REFERENCES `t_siswa_ihqbal` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `t_nilai_ihqbal_pelajaran_id_foreign` FOREIGN KEY (`pelajaran_id`) REFERENCES `t_pelajaran_ihqbal` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

SET FOREIGN_KEY_CHECKS=1;

-- DATA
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
