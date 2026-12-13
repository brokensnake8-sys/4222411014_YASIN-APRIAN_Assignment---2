import pytest

from robot_control.pid import PID


def test_hanya_proporsional():
    pid = PID(kp=2.0, ki=0.0, kd=0.0, out_min=-10, out_max=10)
    assert pid.update(setpoint=1.0, measurement=0.0, dt=0.01) == pytest.approx(2.0)


def test_integral_terakumulasi():
    pid = PID(kp=0.0, ki=1.0, kd=0.0, out_min=-10, out_max=10)
    for _ in range(100):
        u = pid.update(1.0, 0.0, 0.01)
    assert u == pytest.approx(1.0)   # error 1 selama 1 detik


def test_derivatif_langkah_kedua():
    pid = PID(kp=0.0, ki=0.0, kd=1.0, out_min=-10, out_max=10)
    assert pid.update(1.0, 0.0, 0.1) == 0.0          # langkah pertama tanpa D
    assert pid.update(1.0, 0.5, 0.1) == pytest.approx(-5.0)


def test_keluaran_tersaturasi():
    pid = PID(kp=100.0, ki=0.0, kd=0.0, out_min=-1, out_max=1)
    assert pid.update(1.0, 0.0, 0.01) == 1.0
    assert pid.update(-1.0, 0.0, 0.01) == -1.0


def test_parameter_tidak_valid():
    with pytest.raises(ValueError):
        PID(1, 0, 0, out_min=1, out_max=-1)
    with pytest.raises(ValueError):
        PID(1, 0, 0).update(1, 0, 0)
