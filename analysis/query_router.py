"""
Decide si usar conocimiento interno o Google.
"""

from data_processing.sensor_info import search_sensor
from services.google_search import google_search

def route_query(query_type, sensor, user_input):
    if query_type == "sensor_query":
        info = search_sensor(sensor)
        if info:
            return f"**{sensor}:** {info}"
        else:
            return google_search(user_input)
    
    return google_search(user_input)
