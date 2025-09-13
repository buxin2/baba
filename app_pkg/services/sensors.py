from typing import Dict, Any


_latest_data: Dict[str, Any] = {
    'heart_rate': 100,
    'spo2': 0.56,
    'body_temperature': 100,
    'environment_temperature': 90
}


def update_sensor_data(data: Dict[str, Any]) -> None:
    global _latest_data
    _latest_data['heart_rate'] = data.get('heart_rate', _latest_data['heart_rate'])
    _latest_data['spo2'] = data.get('spo2', _latest_data['spo2'])
    _latest_data['body_temperature'] = data.get('body_temperature', _latest_data['body_temperature'])
    _latest_data['environment_temperature'] = data.get('environment_temperature', _latest_data['environment_temperature'])


def update_servo_angles(servo1: int, servo2: int) -> None:
    global _latest_data
    _latest_data['servo1_angle'] = int(servo1)
    _latest_data['servo2_angle'] = int(servo2)


def get_latest_data() -> Dict[str, Any]:
    return _latest_data


