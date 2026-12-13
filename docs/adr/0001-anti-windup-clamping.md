# ADR 0001: Anti-windup PID menggunakan metode clamping

- **Status:** Diterima
- **Tanggal:** 2026-12-13

## Konteks
Keluaran PID dibatasi ke [−1, 1] karena merepresentasikan PWM motor. Saat setpoint berada di luar kemampuan motor, keluaran mentok di batas, tetapi integrator terus menumpuk error. Pada simulasi (setpoint 15 rad/s selama 2 s lalu turun ke 5 rad/s), motor tanpa anti-windup tetap tertahan di 10 rad/s hingga akhir simulasi.

## Pilihan yang dipertimbangkan
1. **Clamping (conditional integration):** integrator tidak diperbarui saat keluaran saturasi dan error mendorong ke arah yang sama.
2. **Back-calculation:** integrator dikurangi sebanding dengan selisih keluaran sebelum dan sesudah saturasi. Membutuhkan satu parameter tambahan (gain tracking Kt).
3. **Membatasi nilai integrator secara langsung:** sederhana, tetapi batasnya harus ditentukan manual dan bergantung pada Ki.

## Keputusan
Memakai **clamping**, karena:
- tidak menambah parameter yang harus di-tuning,
- logikanya mudah diuji dengan unit test,
- cukup ringan untuk dipindahkan ke firmware mikrokontroler.

## Konsekuensi
- Dengan anti-windup, respon awal menjadi lebih lambat (settling naik dari 0,25 s menjadi 1,24 s dengan Ki = 1,0), sehingga Ki dinaikkan menjadi 3,0 (settling 0,39 s, overshoot 0 %).
- Perilaku lama masih bisa dibandingkan dengan `PID(..., anti_windup=False)`.
