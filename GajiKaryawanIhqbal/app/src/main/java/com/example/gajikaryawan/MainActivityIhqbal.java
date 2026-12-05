package com.example.gajikaryawan;

import android.content.Intent;
import android.os.Bundle;
import android.widget.Button;

import androidx.appcompat.app.AppCompatActivity;

public class MainActivityIhqbal extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main_ihqbal);

        Button btnInfoGaji = findViewById(R.id.btnInfoGajiIhqbal);
        Button btnPetunjuk = findViewById(R.id.btnPetunjukIhqbal);
        Button btnTentang  = findViewById(R.id.btnTentangIhqbal);
        Button btnExit     = findViewById(R.id.btnExitIhqbal);

        btnInfoGaji.setOnClickListener(v ->
                startActivity(new Intent(this, GajiActivityIhqbal.class)));

        btnPetunjuk.setOnClickListener(v ->
                startActivity(new Intent(this, PetunjukActivityIhqbal.class)));

        btnTentang.setOnClickListener(v ->
                startActivity(new Intent(this, TentangActivityIhqbal.class)));

        btnExit.setOnClickListener(v -> finishAffinity());
    }
}
