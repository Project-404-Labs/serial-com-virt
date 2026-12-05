import json
import random
import time
import serial

PORT = '/dev/ttyGS0'
BAUD_RATE = 115200
SEND_INTERVAL = 1.0

streamInfo = 0

buzzer_state = "OFF"
EXPECTED_PIN = 1234

ser = serial.Serial(PORT, BAUD_RATE, timeout=0.1, write_timeout=1)
last_sent = 0.0

def send_json(payload: dict):
    try:
        message = json.dumps(payload) + "\n"
        ser.write(message.encode("utf-8"))
        print(f"Sent: {message.strip()}")
    except serial.SerialTimeoutException:
        print("Warning: Write timeout")

try:
    print(f"Simulator running on {PORT}...")
    while True:
        if ser.in_waiting > 0:
            raw_line = ser.readline().decode("utf-8", errors="ignore").strip()

            if raw_line:
                try:
                    data = json.loads(raw_line)
                    print(f"Received: {data}")

                    if "BUZZ" in data:
                        action = str(data["BUZZ"]).upper()
                        if action in ("ON", "OFF"):
                            buzzer_state = action
                            print(f"[BUZZER] Turned {buzzer_state}")
                            send_json({"BUZZ_STATUS": buzzer_state})
                        else:
                            send_json({"error": "Invalid BUZZ value"})

                    elif "PIN" in data:
                        received_pin = data["PIN"]
                        try:
                            is_valid = int(received_pin) == EXPECTED_PIN
                        except (ValueError, TypeError):
                            is_valid = False

                        if is_valid:
                            print("[AUTH] PIN verified! Access granted.")
                            send_json({"PIN_STATUS": "AUTHORISED"})
                            streamInfo = 1
                        else:
                            print(f"[AUTH] Invalid PIN received: {received_pin}")
                            send_json({"PIN_STATUS": "UNAUTHORISED"})

                    else:
                        print(f"Unknown JSON command: {data}")

                except json.JSONDecodeError:
                    print(f"Invalid JSON received: {raw_line}")

        now = time.monotonic()
        if streamInfo == 1 and now - last_sent >= SEND_INTERVAL:
            telemetry = {
                "mq2": random.randint(20, 100),
                "rh": random.randint(60, 70),
                "temp": random.randint(30, 33),
                "soil_moisture": random.randint(50, 60)
            }
            send_json(telemetry)
            last_sent = now

        time.sleep(0.01)

except KeyboardInterrupt:
    print("\nStopping simulator.")
finally:
    ser.close()
