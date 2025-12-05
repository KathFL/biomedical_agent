"""
utils.py — Funciones auxiliares para el proyecto
-----------------------------------------------
Funciones para:
- leer ficheros (texto, binario)
- detectar tipo MIME
- convertir binarios a base64
- parsear CSV a lista de dicts
- normalizar/limpiar texto
- cargar un .owl como texto (para usar como contexto)
"""

import os
import csv
import base64
import mimetypes
import tempfile
from typing import List, Dict, Optional


def read_text_file(path: str, encoding: str = "utf-8") -> str:
    """
    Lee un fichero de texto y devuelve su contenido como string.
    """
    with open(path, "r", encoding=encoding, errors="ignore") as f:
        return f.read()


def read_binary_file(path: str) -> bytes:
    """
    Lee un fichero binario y devuelve bytes.
    """
    with open(path, "rb") as f:
        return f.read()


def binary_to_base64(data: bytes) -> str:
    """
    Convierte bytes a una cadena base64 (útil para enviar imágenes a APIs).
    """
    return base64.b64encode(data).decode("utf-8")


def detect_mime_type(path: str) -> str:
    """
    Detecta el tipo MIME basado en la extensión del fichero.
    """
    mime, _ = mimetypes.guess_type(path)
    return mime or "application/octet-stream"


def parse_csv_to_dicts(path: str, delimiter: str = ",") -> List[Dict[str, str]]:
    """
    Parsea un CSV y devuelve una lista de diccionarios (header -> valor).
    Maneja archivos con o sin BOM y con distintas codificaciones (intenta utf-8 luego latin-1).
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"El archivo no existe: {path}")

    # Intentar primero con utf-8, si falla usar latin-1
    for enc in ("utf-8", "latin-1", "cp1252"):
        try:
            with open(path, "r", encoding=enc, errors="strict") as csvfile:
                reader = csv.DictReader(csvfile, delimiter=delimiter)
                return [row for row in reader]
        except Exception:
            continue
    # Si llegamos aquí, lanzar error
    raise UnicodeDecodeError("No se pudo decodificar el CSV con las codificaciones probadas.")


def load_owl_as_text(path: str, encoding: str = "utf-8") -> str:
    """
    Lee un archivo .owl (XML/RDF) y devuelve el contenido como texto.
    Útil para inyectar la ontología como contexto en prompts si no quieres convertirla a JSON.
    """
    return read_text_file(path, encoding=encoding)


def save_temp_binary_file(data: bytes, suffix: Optional[str] = None) -> str:
    """
    Guarda bytes en un fichero temporal y devuelve la ruta.
    Útil cuando una API necesita un archivo físico (por ejemplo, para enviar multipart/form-data).
    """
    fd, tmp_path = tempfile.mkstemp(suffix=suffix)
    os.close(fd)
    with open(tmp_path, "wb") as f:
        f.write(data)
    return tmp_path


def normalize_text(text: str) -> str:
    """
    Limpia y normaliza texto simple:
    - recorta espacios
    - unifica saltos de línea
    - reduce espacios múltiples
    - convierte a NFC (si es necesario)
    """
    if text is None:
        return ""
    # recortar y normalizar saltos de línea
    t = text.strip().replace("\r\n", "\n").replace("\r", "\n")
    # reducir múltiples espacios
    parts = [line.strip() for line in t.split("\n")]
    return "\n".join([p for p in parts if p])


def detect_sensor_in_text(text: str, keywords: Optional[Dict[str, List[str]]] = None) -> Optional[str]:
    """
    Búsqueda simple de palabras clave para detectar tipo de sensor en un texto.
    Devuelve la clave detectada (ej. 'ECG', 'EEG', 'PPG', 'EDA', ...) o None si no detecta nada.
    Puedes pasar un diccionario 'keywords' para personalizar el mapeo.
    """
    if not text:
        return None

    # Mapa por defecto
    default_keywords = {
        "ECG": ["ecg", "electrocardiograma", "cardíaco", "cardiaco", "qrs", "p wave", "p-qrs-t"],
        "EEG": ["eeg", "electroencefalograma", "cerebral", "onda alpha", "onda beta", "delta"],
        "PPG": ["ppg", "fotopletismografía", "pulso", "oxímetro", "spo2", "spO2"],
        "EDA": ["eda", "gsr", "galvánica", "conductancia", "sudor"],
        "EMG": ["emg", "electromiografía", "muscular", "musculo"],
        "TEMP": ["temperatura", "mlx90614", "thermopile", "infrared"],
    }
    kws = keywords or default_keywords

    text_low = text.lower()
    for sensor, words in kws.items():
        for w in words:
            if w.lower() in text_low:
                return sensor
    return None


# Demo / pruebas rápidas
if __name__ == "__main__":
    print("utils.py demo")
    # prueba normalize_text
    raw = "  Hola   \n\nEsto  es   una prueba\r\n"
    print("normalize_text:", normalize_text(raw))

    # prueba detect_sensor_in_text
    print("detect_sensor:", detect_sensor_in_text("Tengo un ECG con ruido en el QRS"))

    # ejemplo parse csv (si tienes un csv local, descomenta)
    # print(parse_csv_to_dicts("ejemplo.csv"))