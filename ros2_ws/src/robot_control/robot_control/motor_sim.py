"""Model motor DC orde-1 sederhana untuk menguji PID tanpa perangkat keras.

tau * dw/dt = K * u - w
w : kecepatan (rad/s), u : perintah PWM ternormalisasi [-1, 1]
"""


class MotorDC:
    def __init__(self, gain=10.0, tau=0.3):
        self.gain = gain      # rad/s per satuan PWM
        self.tau = tau        # konstanta waktu (s)
        self.w = 0.0

    def step(self, u, dt):
        self.w += (self.gain * u - self.w) * dt / self.tau
        return self.w


def simulasi(pid, setpoint=5.0, durasi=3.0, dt=0.01, motor=None):
    """Jalankan loop tertutup PID + motor, kembalikan list (t, w, u)."""
    motor = motor or MotorDC()
    data = []
    w = 0.0
    for k in range(int(durasi / dt)):
        u = pid.update(setpoint, w, dt)
        w = motor.step(u, dt)
        data.append((k * dt, w, u))
    return data


def ringkasan(data, setpoint):
    """Overshoot (%), waktu settling 2% (s), dan error akhir."""
    ws = [w for _, w, _ in data]
    overshoot = max(0.0, (max(ws) - setpoint) / setpoint * 100)
    settling = None
    for t, w, _ in reversed(data):
        if abs(w - setpoint) > 0.02 * setpoint:
            settling = t
            break
    return {'overshoot_persen': overshoot,
            'settling_s': settling if settling is not None else 0.0,
            'error_akhir': setpoint - ws[-1]}


if __name__ == '__main__':
    import sys
    sys.path.insert(0, '.')
    from robot_control.pid import PID
    kp, ki, kd = (float(a) for a in sys.argv[1:4]) if len(sys.argv) >= 4 else (0.3, 0.3, 0.0)
    hasil = ringkasan(simulasi(PID(kp, ki, kd)), 5.0)
    print(f'Kp={kp} Ki={ki} Kd={kd} -> {hasil}')
