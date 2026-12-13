"""Pengendali PID diskrit untuk kecepatan motor.

u(t) = Kp*e(t) + Ki*integral(e dt) + Kd*de/dt
Keluaran dibatasi (saturasi) pada [out_min, out_max], misalnya batas PWM.

Anti-windup (metode clamping): saat keluaran sudah saturasi dan error masih
mendorong ke arah yang sama, integrator tidak ditambah. Tanpa ini integrator
terus membesar ketika aktuator mentok, sehingga robot overshoot lama setelah
setpoint berubah.
"""


class PID:
    def __init__(self, kp, ki, kd, out_min=-1.0, out_max=1.0, anti_windup=True):
        if out_min >= out_max:
            raise ValueError('out_min harus lebih kecil dari out_max')
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.out_min = out_min
        self.out_max = out_max
        self.anti_windup = anti_windup
        self.reset()

    def reset(self):
        """Kosongkan integrator dan error sebelumnya."""
        self.integral = 0.0
        self.prev_error = None

    def update(self, setpoint, measurement, dt):
        """Hitung satu langkah PID. dt dalam detik, harus > 0."""
        # dt dipakai sebagai pembagi pada suku derivatif: dt = 0 memicu
        # ZeroDivisionError, dan dt < 0 membalik tanda derivatif serta membuat
        # integrator berjalan mundur. Karena itu dt wajib positif.
        if dt <= 0:
            raise ValueError('dt harus lebih besar dari nol')
        error = setpoint - measurement
        derivative = 0.0 if self.prev_error is None else (error - self.prev_error) / dt
        self.prev_error = error

        integral_baru = self.integral + error * dt
        u = self.kp * error + self.ki * integral_baru + self.kd * derivative
        u_sat = min(self.out_max, max(self.out_min, u))

        mentok_atas = u > self.out_max and error > 0
        mentok_bawah = u < self.out_min and error < 0
        if not (self.anti_windup and (mentok_atas or mentok_bawah)):
            self.integral = integral_baru
        return u_sat
