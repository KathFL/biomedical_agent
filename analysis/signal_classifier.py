"""
Clasificador simple que determina
si la consulta es sobre un sensor biomédico.
"""

from data_processing.sensor_info import SENSOR_DATABASE

def classify_query(user_input: str):
    user_input_low = user_input.lower()
    for sensor in SENSOR_DATABASE:
        if sensor.lower() in user_input_low:
            return "sensor_query", sensor
    return "general_query", None