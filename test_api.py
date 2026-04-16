import requests

url = "http://127.0.0.1:5000/predict"

data = {
    "features": [
        25,   # soil_moisture
        24,   # soil_temperature
        30,   # air_temperature
        60,   # humidity
        800,  # light
        200,  # gas
        2,    # rainfall
        0,    # ir_motion
        24-30,
        30-(60/10)
    ]
}

try:
    response = requests.post(url, json=data)
    
    print("Status Code:", response.status_code)
    print("Response:", response.text)

except Exception as e:
    print("Error:", e)