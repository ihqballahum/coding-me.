package com.example.gajikaryawan;

import android.os.Bundle;
import android.widget.Button;

import androidx.appcompat.app.AppCompatActivity;

public class PetunjukActivityIhqbal extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_petunjuk_ihqbal);

        Button btnKembali = findViewById(R.id.btnKembaliIhqbal);
        btnKembali.setOnClickListener(v -> finish());
    }
}
