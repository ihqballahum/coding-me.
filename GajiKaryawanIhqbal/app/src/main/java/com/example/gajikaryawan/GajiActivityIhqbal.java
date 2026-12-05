package com.example.gajikaryawan;

import android.os.Bundle;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;

import java.text.NumberFormat;
import java.util.Locale;

public class GajiActivityIhqbal extends AppCompatActivity {

    private static final double TUNJ_MAKAN_PER_HARI = 10000;
    private static final double TUNJ_TRANSPORT_PER_HARI = 5000;
    private static final double TARIF_PAJAK = 0.10;

    EditText edtNik, edtNama, edtGajiPokok, edtTunjanganJabatan, edtHariKerja;
    TextView tvNik, tvNama, tvTunjMakan, tvTunjTransport, tvGajiKotor, tvPajak, tvGajiBersih;
    Button btnHitung, btnReset, btnKembali;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_gaji_ihqbal);

        edtNik = findViewById(R.id.edtNikIhqbal);
        edtNama = findViewById(R.id.edtNamaIhqbal);
        edtGajiPokok = findViewById(R.id.edtGajiPokokIhqbal);
        edtTunjanganJabatan = findViewById(R.id.edtTunjanganJabatanIhqbal);
        edtHariKerja = findViewById(R.id.edtHariKerjaIhqbal);

        tvNik = findViewById(R.id.tvNikIhqbal);
        tvNama = findViewById(R.id.tvNamaIhqbal);
        tvTunjMakan = findViewById(R.id.tvTunjMakanIhqbal);
        tvTunjTransport = findViewById(R.id.tvTunjTransportIhqbal);
        tvGajiKotor = findViewById(R.id.tvGajiKotorIhqbal);
        tvPajak = findViewById(R.id.tvPajakIhqbal);
        tvGajiBersih = findViewById(R.id.tvGajiBersihIhqbal);

        btnHitung = findViewById(R.id.btnHitungIhqbal);
        btnReset = findViewById(R.id.btnResetIhqbal);
        btnKembali = findViewById(R.id.btnKembaliIhqbal);

        btnHitung.setOnClickListener(v -> hitung());
        btnReset.setOnClickListener(v -> reset());
        btnKembali.setOnClickListener(v -> finish());
    }

    private void hitung() {
        String nik = edtNik.getText().toString().trim();
        String nama = edtNama.getText().toString().trim();
        String sGajiPokok = edtGajiPokok.getText().toString().trim();
        String sTunjJabatan = edtTunjanganJabatan.getText().toString().trim();
        String sHari = edtHariKerja.getText().toString().trim();

        if (nik.isEmpty() || nama.isEmpty() || sGajiPokok.isEmpty()
                || sTunjJabatan.isEmpty() || sHari.isEmpty()) {
            Toast.makeText(this, "Semua data harus diisi!", Toast.LENGTH_SHORT).show();
            return;
        }

        double gajiPokok = Double.parseDouble(sGajiPokok);
        double tunjJabatan = Double.parseDouble(sTunjJabatan);
        int hariKerja = Integer.parseInt(sHari);

        // Proses
        double tunjMakan = hariKerja * TUNJ_MAKAN_PER_HARI;
        double tunjTransport = hariKerja * TUNJ_TRANSPORT_PER_HARI;
        double gajiKotor = gajiPokok + tunjJabatan + tunjMakan + tunjTransport;
        double pajak = gajiKotor * TARIF_PAJAK;
        double gajiBersih = gajiKotor - pajak;

        // Output
        tvNik.setText(": " + nik);
        tvNama.setText(": " + nama);
        tvTunjMakan.setText(": " + rupiah(tunjMakan));
        tvTunjTransport.setText(": " + rupiah(tunjTransport));
        tvGajiKotor.setText(": " + rupiah(gajiKotor));
        tvPajak.setText(": " + rupiah(pajak));
        tvGajiBersih.setText(": " + rupiah(gajiBersih));
    }

    private void reset() {
        edtNik.setText("");
        edtNama.setText("");
        edtGajiPokok.setText("");
        edtTunjanganJabatan.setText("");
        edtHariKerja.setText("");
        String kosong = ": -";
        tvNik.setText(kosong);
        tvNama.setText(kosong);
        tvTunjMakan.setText(kosong);
        tvTunjTransport.setText(kosong);
        tvGajiKotor.setText(kosong);
        tvPajak.setText(kosong);
        tvGajiBersih.setText(kosong);
        edtNik.requestFocus();
    }

    private String rupiah(double nilai) {
        return NumberFormat.getCurrencyInstance(new Locale("id", "ID")).format(nilai);
    }
}
