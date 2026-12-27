import ast
import os

import requests
from dotenv import load_dotenv


def get_sensebox_ids():
    """
    Returns the list of senseBox IDs from the .env file.
    This function retrieves the senseBox IDs from the environment variables.
    """
    load_dotenv()
    sensebox_ids = os.getenv("SenseBoxIDs")
    return ast.literal_eval(sensebox_ids) if sensebox_ids else [""]

def get_sensors_data(sensebox_id: str):
    """
    Returns the sensor data for a given senseBox ID.
    This function retrieves the sensor data from the environment variables.
    """
    response = requests.get(f"https://api.opensensemap.org/boxes/{sensebox_id}",
        headers={"Accept": "application/json"}, timeout=5)
    response.raise_for_status()
    return response.json().get("sensors", [])
