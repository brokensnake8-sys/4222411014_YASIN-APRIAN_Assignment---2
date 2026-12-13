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
