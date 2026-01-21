import subprocess
import serial
import time

# ===== USER SETTINGS =====
ARDUINO_CLI = r"C:\Program Files\Arduino CLI\arduino-cli.exe"  # change if needed
SKETCH_PATH = r"C:\Arduino\ForceLogger\ForceLogger.ino"
PORT = "COM3"        # change to your Arduino port
BAUD = 9600
OUTPUT_FILE = "force_readings.txt"
# =========================

# 1. Upload Arduino sketch
print("Uploading Arduino sketch...")
subprocess.run([
    ARDUINO_CLI,
    "upload",
    "-p", PORT,
    "--fqbn", "arduino:avr:uno",
    SKETCH_PATH
], check=True)

print("Upload complete. Waiting for Arduino reset...")
time.sleep(3)

# 2. Open serial connection
ser = serial.Serial(PORT, BAUD)

# 3. Log data to file
print("Logging data...")
with open(OUTPUT_FILE, "w") as f:
    f.write("time_ms,force_avg\n")
    while True:
        line = ser.readline().decode().strip()
        print(line)
        f.write(line + "\n")
