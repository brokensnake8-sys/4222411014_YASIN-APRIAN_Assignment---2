#!/usr/bin/env python3
"""Buat grafik respon PID untuk README (docs/images/).

Jalankan dari folder ros2_ws/src/robot_control:
    python scripts/plot_respon.py
"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from robot_control.motor_sim import MotorDC, ringkasan, simulasi  # noqa: E402
from robot_control.pid import PID  # noqa: E402

KELUAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..',
                                      'docs', 'images'))
BIRU, ORANYE, AQUA = '#257de0', '#f47230', '#00b894'
TEKS, TEKS2, GRID = '#191919', '#666666', '#e6e6e6'

plt.rcParams.update({
    'font.size': 10, 'axes.edgecolor': GRID, 'axes.labelcolor': TEKS2,
    'xtick.color': TEKS2, 'ytick.color': TEKS2, 'axes.grid': True,
    'grid.color': GRID, 'grid.linewidth': 0.8, 'axes.spines.top': False,
    'axes.spines.right': False, 'legend.frameon': False,
})


def label_ujung(ax, x, y, teks, warna):
    ax.annotate(teks, (x, y), xytext=(6, 0), textcoords='offset points',
                va='center', fontsize=9, color=TEKS)
    ax.plot([x], [y], 'o', ms=4, color=warna)


def grafik_tuning():
    sp = 5.0
    kasus = [
        ('Awal  Kp=0.3 Ki=0.3', PID(0.3, 0.3, 0.0), BIRU),
        ('Kp=0.5 Ki=1.0 + anti-windup', PID(0.5, 1.0, 0.0), ORANYE),
        ('Final  Kp=0.5 Ki=3.0 + anti-windup', PID(0.5, 3.0, 0.0), AQUA),
    ]
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=150)
    ax.axhline(sp, color=TEKS2, lw=1, ls='--')
    ax.text(0.02, sp + 0.12, 'setpoint 5 rad/s', color=TEKS2, fontsize=9)
    for nama, pid, warna in kasus:
        data = simulasi(pid, setpoint=sp, durasi=3.0)
        h = ringkasan(data, sp)
        t = [d[0] for d in data]
        w = [d[1] for d in data]
        ts = h['settling_s']
        teks_ts = '> 3 s' if ts >= t[-1] else f'{ts:.2f} s'
        ax.plot(t, w, color=warna, lw=2, label=f'{nama}  (settling {teks_ts})')
    ax.set_xlabel('waktu (s)')
    ax.set_ylabel('kecepatan motor (rad/s)')
    ax.set_xlim(0, 3.0)
    ax.set_ylim(0, 6)
    ax.set_title('Respon step kecepatan motor untuk tiga set parameter PID',
                 loc='left', color=TEKS, fontsize=11)
    ax.legend(loc='lower right', fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(KELUAR, 'respon_step_tuning.png'))
    plt.close(fig)


def skenario(pid, dt=0.01):
    motor, w = MotorDC(), 0.0
    t, ws, sps = [], [], []
    for k in range(400):
        sp = 15.0 if k < 200 else 5.0
        w = motor.step(pid.update(sp, w, dt), dt)
        t.append(k * dt)
        ws.append(w)
        sps.append(sp)
    return t, ws, sps


def grafik_anti_windup():
    t, w_tanpa, sps = skenario(PID(0.5, 3.0, 0.0, anti_windup=False))
    _, w_dengan, _ = skenario(PID(0.5, 3.0, 0.0, anti_windup=True))
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=150)
    ax.step(t, sps, where='post', color=TEKS2, lw=1, ls='--')
    ax.text(0.05, 14.4, 'setpoint 15 rad/s', color=TEKS2, fontsize=9)
    ax.text(3.0, 5.4, 'setpoint 5 rad/s', color=TEKS2, fontsize=9)
    ax.axhline(10, color=TEKS2, lw=0.8, ls=':')
    ax.text(0.05, 10.3, 'batas kecepatan motor (PWM 100 %)', color=TEKS2, fontsize=9)
    ax.plot(t, w_tanpa, color=ORANYE, lw=2, label='Tanpa anti-windup')
    ax.plot(t, w_dengan, color=BIRU, lw=2, label='Dengan anti-windup')
    label_ujung(ax, t[-1], w_tanpa[-1], f'{w_tanpa[-1]:.1f} rad/s', ORANYE)
    label_ujung(ax, t[-1], w_dengan[-1], f'{w_dengan[-1]:.1f} rad/s', BIRU)
    ax.axvline(2.0, color=GRID, lw=1)
    ax.set_xlabel('waktu (s)')
    ax.set_ylabel('kecepatan motor (rad/s)')
    ax.set_xlim(0, 4.6)
    ax.set_ylim(0, 16)
    ax.set_title('Efek anti-windup saat setpoint melebihi kemampuan motor',
                 loc='left', color=TEKS, fontsize=11)
    ax.legend(loc='upper right', fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(KELUAR, 'efek_anti_windup.png'))
    plt.close(fig)


if __name__ == '__main__':
    os.makedirs(KELUAR, exist_ok=True)
    grafik_tuning()
    grafik_anti_windup()
    print('Grafik disimpan di', KELUAR)
