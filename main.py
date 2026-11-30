import json
import random
import time

import serial

PORT = '/dev/ttyGS0'
BAUD_RATE = 115200

ser = serial.Serial(PORT, BAUD_RATE, timeout=0)

try:
    while True:
            payload = {
                "mq2": random.randint(0, 1000),
                "rh": random.randint(50, 70),
                "temp": random.randint(10, 50),
                "soil_moisture": random.randint(0, 100)
            }
            message = json.dumps(payload) + "\n"
            ser.write(message.encode("utf-8"))
            print(f"Payload: {message.strip()}")
            time.sleep(1)
except KeyboardInterrupt:
    print("\nStopping simulator.")
finally:
    ser.close()
