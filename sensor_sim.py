import paho.mqtt.client as mqtt
import time
import random

# --- CONFIGURATION ---
BROKER = "localhost"
PORT = 1883
TOPIC = "factory/machine1/temp"

# Setup MQTT Client
# Note: Using CallbackAPIVersion.VERSION2 to match latest paho-mqtt
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

print(f"🚀 Connecting to Broker at {BROKER}...")

try:
    client.connect(BROKER, PORT)
except Exception as e:
    print(f"❌ Could not connect to MQTT Broker. Is Docker running? \nError: {e}")
    exit()

print("✅ Connected! Sending sensor data every 2 seconds...")
print("Press Ctrl+C to stop.")

try:
    while True:
        # 1. Generate normal temperature (between 20 and 30 degrees)
        temp = round(random.uniform(20.0, 30.0), 2)
        
        # 2. Occasionally simulate an AIoT 'Anomaly' (High Heat Spike)
        if random.random() > 0.9:  # 10% chance of a spike
            temp = round(random.uniform(85.0, 95.0), 2)
            print("⚠️ SIMULATING OVERHEAT SPIKE!")

        # 3. Publish to MQTT
        client.publish(TOPIC, temp)
        print(f"📡 Sent: {temp}°C to {TOPIC}")
        
        time.sleep(2)

except KeyboardInterrupt:
    print("\n🛑 Sensor stopped by user.")
    client.disconnect()