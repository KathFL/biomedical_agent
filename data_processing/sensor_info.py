"""
Base de conocimiento interna sobre sensores biomédicos.
"""

SENSOR_DATABASE = {
    "ECG": "Mide la actividad eléctrica del corazón. Usado para arritmias.",
    "EEG": "Registra la actividad eléctrica del cerebro. Útil para epilepsia.",
    "PPG": "Detecta cambios volumétricos en el flujo sanguíneo. Usado en oximetría.",
    "EDA": "Mide la respuesta galvánica de la piel. Usado para estrés.",
    "EMG": "Registra actividad muscular.",
    "SpO2": "Saturación de oxígeno.",
    "IMU": "Acelerómetro y giroscopio para movimiento."
}

def search_sensor(name: str):
    name = name.upper()
    return SENSOR_DATABASE.get(name, None)