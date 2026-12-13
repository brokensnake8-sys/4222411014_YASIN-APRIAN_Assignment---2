from robot_control.motor_sim import MotorDC
from robot_control.pid import PID


def skenario_setpoint_tak_tercapai(pid):
    """2 s setpoint 15 rad/s (di atas kemampuan motor 10 rad/s), lalu turun ke 5."""
    motor, w, dt = MotorDC(), 0.0, 0.01
    for k in range(400):
        sp = 15.0 if k < 200 else 5.0
        w = motor.step(pid.update(sp, w, dt), dt)
    return w, pid.integral


def test_tanpa_anti_windup_robot_tertahan_di_kecepatan_tinggi():
    w, _ = skenario_setpoint_tak_tercapai(PID(0.5, 1.0, 0.0, anti_windup=False))
    assert w > 9.0          # 2 s setelah setpoint turun, masih jauh dari 5


def test_anti_windup_kembali_ke_setpoint():
    w, integral = skenario_setpoint_tak_tercapai(PID(0.5, 1.0, 0.0))
    assert abs(w - 5.0) < 0.1
    assert abs(integral) < 1.5
