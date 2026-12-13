<div align="center">

# robot-yasin

**Latihan Version Control & CI/CD untuk sistem robot: pengendali PID kecepatan motor dengan anti-windup**

[![robot-ci](https://github.com/brokensnake8-sys/4222411014_YASIN-APRIAN_Assignment---2/actions/workflows/robot-ci.yml/badge.svg)](https://github.com/brokensnake8-sys/4222411014_YASIN-APRIAN_Assignment---2/actions/workflows/robot-ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![pytest](https://img.shields.io/badge/tested_with-pytest-0A9EDC?logo=pytest&logoColor=white)
![Conventional Commits](https://img.shields.io/badge/Conventional_Commits-1.0.0-FE5196?logo=conventionalcommits&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

Assignment 2 · Arsitektur Sistem Robot Cerdas (RET502) · Politeknik Negeri Batam<br>
Yasin Aprian · 4222411014

</div>

---

## Isi

- [Tentang](#tentang)
- [Hasil Simulasi](#hasil-simulasi)
- [Cara Kerja PID](#cara-kerja-pid)
- [Struktur Repositori](#struktur-repositori)
- [Mulai Cepat](#mulai-cepat)
- [Alur Kerja Git](#alur-kerja-git)
- [Pipeline CI](#pipeline-ci)
- [Dokumen Pendukung](#dokumen-pendukung)

---

## Tentang

Repositori ini dibuat untuk mempraktikkan alur kerja *version control* pada proyek robot, mengikuti modul **Version Control System dalam Pengembangan Sistem Robot**. Isinya:

| Poin tugas | Wujud di repo ini |
|---|---|
| Struktur monorepo + `.gitignore` & `.gitattributes` | Folder `hardware/`, `firmware/`, `ros2_ws/src/`, `docker/`, `docs/`, `.github/workflows/` |
| Program PID + ≥ 5 commit Conventional Commits | [`pid.py`](ros2_ws/src/robot_control/robot_control/pid.py), riwayat commit `feat`, `test`, `tune`, `ci`, `docs` |
| Branch `feature/anti-windup` + Pull Request + review | [Pull Request #1](https://github.com/brokensnake8-sys/4222411014_YASIN-APRIAN_Assignment---2/pull/1) |
| Workflow CI dengan unit test | [`.github/workflows/robot-ci.yml`](.github/workflows/robot-ci.yml), 8 unit test |
| Tag `v0.1.0` + release notes | Halaman *Releases* dan [`CHANGELOG.md`](CHANGELOG.md) |

Karena belum ada motor fisik, PID diuji pada **model motor DC orde-1** (`motor_sim.py`). Hasilnya bisa dilihat di bawah.

---

## Hasil Simulasi

### Tuning parameter

<p align="center"><img src="docs/images/respon_step_tuning.png" width="85%" alt="Respon step tiga set parameter PID"></p>

| Parameter | Anti-windup | Settling 2 % | Overshoot | Keterangan |
|---|:--:|:--:|:--:|---|
| Kp=0.3, Ki=0.3 | ya | > 3 s | 0 % | Terlalu lambat |
| Kp=0.5, Ki=1.0 | ya | 1,24 s | 0 % | Cepat di awal, tetapi lambat mendekati setpoint |
| **Kp=0.5, Ki=3.0** | **ya** | **0,39 s** | **0 %** | **Dipakai** ([`config/pid.yaml`](ros2_ws/src/robot_control/config/pid.yaml)) |

### Kenapa perlu anti-windup?

<p align="center"><img src="docs/images/efek_anti_windup.png" width="85%" alt="Perbandingan dengan dan tanpa anti-windup"></p>

Selama 2 detik pertama, setpoint 15 rad/s berada di atas kemampuan motor (10 rad/s), sehingga PWM mentok di 100 %. Tanpa anti-windup, integrator terus menumpuk error selama itu. Akibatnya, ketika setpoint diturunkan ke 5 rad/s, motor **tetap tertahan di 10 rad/s** sampai akhir simulasi. Dengan anti-windup, integrator berhenti bertambah saat PWM mentok, dan motor kembali ke 5 rad/s dalam waktu kurang dari setengah detik.

Grafik dibuat ulang dengan:

```bash
cd ros2_ws/src/robot_control
python scripts/plot_respon.py
```

---

## Cara Kerja PID

```
e(t) = setpoint − kecepatan
u(t) = Kp·e(t) + Ki·∫e dt + Kd·de/dt        → dibatasi ke [−1, 1] (PWM)
```

**Anti-windup (clamping).** Integrator hanya diperbarui jika keluaran **tidak** sedang mentok, atau jika error justru membantu keluaran keluar dari batas:

```python
mentok_atas  = u > out_max and error > 0
mentok_bawah = u < out_min and error < 0
if not (anti_windup and (mentok_atas or mentok_bawah)):
    self.integral = integral_baru
```

Alasan memilih metode ini dicatat di [ADR 0001](docs/adr/0001-anti-windup-clamping.md).

---

## Struktur Repositori

```
robot-yasin/
├── hardware/                     # skematik KiCad, BOM, tautan CAD
├── firmware/                     # low level: STM32/ESP32
├── ros2_ws/src/
│   ├── robot_description/        # URDF/Xacro, mesh (Git LFS)
│   ├── robot_control/            # ← pengendali PID (isi utama tugas)
│   │   ├── robot_control/
│   │   │   ├── pid.py            #    kelas PID + anti-windup
│   │   │   └── motor_sim.py      #    model motor DC untuk uji
│   │   ├── config/pid.yaml       #    parameter hasil tuning
│   │   ├── scripts/plot_respon.py#    pembuat grafik
│   │   └── test/                 #    8 unit test (pytest)
│   ├── robot_navigation/         # Nav2, SLAM
│   └── robot_perception/         # deteksi objek, AI
├── docker/                       # lingkungan build
├── docs/
│   ├── adr/                      # Architecture Decision Records
│   └── images/                   # grafik untuk README
├── .github/
│   ├── workflows/robot-ci.yml    # pipeline CI
│   └── pull_request_template.md
├── .gitignore  .gitattributes
├── CHANGELOG.md  CONTRIBUTING.md  LICENSE
└── README.md
```

---

## Mulai Cepat

```bash
git clone https://github.com/brokensnake8-sys/4222411014_YASIN-APRIAN_Assignment---2.git robot-yasin
cd robot-yasin/ros2_ws/src/robot_control
pip install pytest matplotlib

python -m pytest -v test                       # jalankan 8 unit test
python robot_control/motor_sim.py 0.5 3.0 0.0  # coba parameter: Kp Ki Kd
python scripts/plot_respon.py                  # buat ulang grafik
```

---

## Alur Kerja Git

```mermaid
gitGraph
    commit id: "chore: monorepo"
    commit id: "feat(ctrl): PID"
    commit id: "test(ctrl): unit test"
    commit id: "feat(sim): motor DC"
    commit id: "tune(ctrl): Ki=1.0"
    commit id: "ci: workflow"
    commit id: "docs: README"
    branch feature/anti-windup
    checkout feature/anti-windup
    commit id: "feat(ctrl): anti-windup"
    commit id: "test(ctrl): uji windup"
    commit id: "tune(ctrl): Ki=3.0"
    commit id: "docs: grafik & dokumen"
    checkout main
    merge feature/anti-windup id: "PR #1" tag: "v0.1.0"
```

- `main` selalu stabil; perubahan masuk lewat Pull Request yang sudah lulus CI dan di-review.
- Pesan commit mengikuti [Conventional Commits](https://www.conventionalcommits.org) dengan lingkup lapisan sistem: `feat(ctrl)`, `test(ctrl)`, `tune(ctrl)`, `feat(sim)`, `ci`, `docs`.
- Versi mengikuti [Semantic Versioning](https://semver.org). Aturan lengkap ada di [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

## Pipeline CI

Setiap **push ke `main`**, **Pull Request ke `main`**, dan **tag `v*`** menjalankan workflow [`robot-ci`](.github/workflows/robot-ci.yml):

```mermaid
flowchart LR
    A[Push / PR / Tag] --> B[Checkout] --> C[Setup Python 3.12] --> D[pip install pytest] --> E[pytest: 8 unit test]
    E -->|lulus| F[✔ status hijau di PR]
    E -->|gagal| G[✘ merge sebaiknya ditahan]
```

---

## Dokumen Pendukung

| Berkas | Isi |
|---|---|
| [`CHANGELOG.md`](CHANGELOG.md) | Daftar perubahan per versi |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Aturan branch, format commit, dan prosedur review |
| [`docs/adr/0001-anti-windup-clamping.md`](docs/adr/0001-anti-windup-clamping.md) | Alasan memilih anti-windup metode clamping |
| [`.github/pull_request_template.md`](.github/pull_request_template.md) | Template deskripsi Pull Request |

---

<div align="center">
Dirilis di bawah <a href="LICENSE">MIT License</a>
</div>
