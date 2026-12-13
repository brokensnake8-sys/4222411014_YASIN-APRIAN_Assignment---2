# robot-yasin

Repositori latihan Version Control dan CI/CD untuk robotika (Assignment 2, RET502).

Struktur monorepo:

```
robot-yasin/
├── hardware/                 # skematik KiCad, BOM, tautan CAD
├── firmware/                 # low level: STM32/ESP32
├── ros2_ws/src/
│   ├── robot_description/    # URDF/Xacro, mesh (LFS)
│   ├── robot_control/        # pengendali (PID)
│   ├── robot_navigation/     # Nav2, SLAM
│   └── robot_perception/     # deteksi objek, AI
├── docker/                   # lingkungan build
├── docs/                     # dokumentasi
└── .github/workflows/        # pipeline CI/CD
```

## Pengendali PID (`ros2_ws/src/robot_control`)

| Berkas | Isi |
|---|---|
| `robot_control/pid.py` | Kelas `PID` diskrit dengan saturasi keluaran |
| `robot_control/motor_sim.py` | Model motor DC orde-1 untuk uji loop tertutup |
| `config/pid.yaml` | Parameter hasil tuning (Kp=0.5, Ki=3.0, Kd=0, anti-windup aktif) |
| `test/` | Unit test yang dijalankan otomatis oleh CI |

### Menjalankan unit test

```bash
cd ros2_ws/src/robot_control
pip install pytest
python -m pytest -v test
```

### Mencoba parameter lain di simulasi

```bash
cd ros2_ws/src/robot_control
python robot_control/motor_sim.py 0.5 3.0 0.0   # Kp Ki Kd
```

## Alur kerja

- Format commit: [Conventional Commits](https://www.conventionalcommits.org), misalnya `feat(ctrl): ...`, `fix(fw): ...`, `tune(ctrl): ...`.
- `main` selalu stabil. Fitur baru dikerjakan di branch `feature/<nama>` lalu digabung lewat Pull Request.
- Setiap push dan Pull Request ke `main` menjalankan workflow `.github/workflows/robot-ci.yml`.
- Versi rilis mengikuti Semantic Versioning (`vMAJOR.MINOR.PATCH`).
