from robot_control.motor_sim import ringkasan, simulasi
from robot_control.pid import PID


def test_parameter_hasil_tuning_cepat_dan_tanpa_overshoot():
    hasil = ringkasan(simulasi(PID(0.5, 1.0, 0.0)), setpoint=5.0)
    assert hasil['settling_s'] < 0.5
    assert hasil['overshoot_persen'] < 2.0
    assert abs(hasil['error_akhir']) < 0.01
