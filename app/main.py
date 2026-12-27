import os

import sensebox
from dotenv import load_dotenv
from fastapi import FastAPI

app = FastAPI()

@app.get("/version")
def version():
    """
    Returns the version of the hivebox application.
    This function retrieves the version information from the .env file.
    """

    # Load environment variables from .env file
    load_dotenv()

    # Retrieve the application version from environment variables
    app_version = os.getenv("APP_VERSION")
    return {"version": app_version}

@app.get("/temperature")
def get_average_temperature():
    """
    Return current average temperature based on all senseBox data
    This function retrieves the temperature information from senseBox data.
    """
    sense_boxes = sensebox.get_sensebox_ids()
    temperatures: list[float] = []

    for sensebox_id in sense_boxes:
        sensors_data = sensebox.get_sensors_data(sensebox_id)
        for sensor in sensors_data:
            if sensor.get("unit") != "°C":
                continue
            measurement = sensor.get("lastMeasurement")
            if measurement is not None:
                temperatures.append(float(measurement["value"]))

    average_temperature = sum(temperatures) / len(temperatures) if temperatures else None
    return {"average_temperature": round(average_temperature, 2)
        if average_temperature is not None else None}
