"""Pengendali PID diskrit untuk kecepatan motor.

u(t) = Kp*e(t) + Ki*integral(e dt) + Kd*de/dt
Keluaran dibatasi (saturasi) pada [out_min, out_max], misalnya batas PWM.
"""


class PID:
    def __init__(self, kp, ki, kd, out_min=-1.0, out_max=1.0):
        if out_min >= out_max:
            raise ValueError('out_min harus lebih kecil dari out_max')
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.out_min = out_min
        self.out_max = out_max
        self.reset()

    def reset(self):
        """Kosongkan integrator dan error sebelumnya."""
        self.integral = 0.0
        self.prev_error = None

    def update(self, setpoint, measurement, dt):
        """Hitung satu langkah PID. dt dalam detik, harus > 0."""
        if dt <= 0:
            raise ValueError('dt harus lebih besar dari nol')
        error = setpoint - measurement
        self.integral += error * dt
        derivative = 0.0 if self.prev_error is None else (error - self.prev_error) / dt
        self.prev_error = error

        u = self.kp * error + self.ki * self.integral + self.kd * derivative
        return min(self.out_max, max(self.out_min, u))
