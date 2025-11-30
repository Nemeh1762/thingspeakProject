import requests
import random
import time

# ThingSpeak Write API Key
WRITE_API_KEY = "MZD0AEJPOTGWOZLQ"

# ThingSpeak Update URL
URL = f"https://api.thingspeak.com/update?api_key={WRITE_API_KEY}"

while True:
    # Generate random temperature & humidity values
    temperature = random.randint(20, 40)   # °C
    humidity = random.randint(30, 80)      # %

    # Send data to ThingSpeak
    response = requests.get(URL + f"&field1={temperature}&field2={humidity}")

    if response.status_code == 200:
        print(f"✔ Data Sent → Temp: {temperature}°C, Humidity: {humidity}%")
    else:
        print("✖ Error sending data:", response.status_code)

    # ThingSpeak requires 15 seconds minimum between updates
    time.sleep(15)
