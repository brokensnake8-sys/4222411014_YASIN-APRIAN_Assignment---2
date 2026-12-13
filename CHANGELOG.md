# Changelog

Format mengikuti [Keep a Changelog](https://keepachangelog.com/id-ID/1.1.0/) dan versi mengikuti [Semantic Versioning](https://semver.org).

## [0.1.0] - 2026-12-13

### Ditambahkan
- Struktur monorepo robot (`hardware/`, `firmware/`, `ros2_ws/src/`, `docker/`, `docs/`) beserta `.gitignore` dan `.gitattributes` untuk Git LFS.
- Kelas `PID` diskrit dengan saturasi keluaran (`robot_control/pid.py`).
- Model motor DC orde-1 untuk uji loop tertutup (`robot_control/motor_sim.py`).
- Anti-windup metode clamping pada integrator, aktif secara default (`anti_windup=True`).
- 8 unit test (pytest) dan workflow GitHub Actions `robot-ci`.
- Skrip pembuat grafik respon (`scripts/plot_respon.py`).
- Dokumen pendukung: README, CONTRIBUTING, ADR 0001, template Pull Request.

### Parameter
- PID kecepatan motor: Kp = 0.5, Ki = 3.0, Kd = 0 (settling 0,39 s, overshoot 0 % pada simulasi).
