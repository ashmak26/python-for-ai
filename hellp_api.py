import requests
latitude = 48.85 #Paris latitude details
longitude = 2.35 #Paris longitude
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
response = requests.get(url)
data = response.json()
print(data)
#data is a nested dictionary, we need to access the 'current_weather' key to get the current weather information
current_weather = data['current_weather']
print("Current weather in Paris:", current_weather['time'], current_weather['temperature'], "°C")
''' 
#see below nested dictionary structure of the response from the API
{
    'latitude': 48.84,
    'longitude': 2.36,
    'timezone': 'GMT',
    'elevation': 46.0,
    'current_units': {
        'temperature_2m': '°C'
    },
    'current': {x`
        'time': '2025-08-01T08:30',
        'temperature_2m': 20.0
    }
}
he temperature is nested inside current, so to get it:
temperature = data['current']['temperature_2m']
print(f"Temperature in Paris: {temperature}°C")
# Output: Temperature in Paris: 20.0°C
'''