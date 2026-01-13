import paho.mqtt.client as mqtt
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS

# --- CONFIGURATION ---
BROKER = "127.0.0.1" 
PORT = 1883
TOPIC = "factory/machine1/temp"

# InfluxDB Connection Info
INFLUX_URL = "http://localhost:8086"
INFLUX_TOKEN = "my-super-secret-token"
INFLUX_ORG = "my_org"
INFLUX_BUCKET = "sensor_data"

# Setup InfluxDB Client
db_client = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
write_api = db_client.write_api(write_options=SYNCHRONOUS)

def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print("✅ Analyst Connected! Saving data to InfluxDB...")
        client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    try:
        temp = float(msg.payload.decode())
        
        # 1. Create a data point for the database
        point = Point("temperature").field("value", temp)
        
        # 2. Write to InfluxDB
        write_api.write(bucket=INFLUX_BUCKET, org=INFLUX_ORG, record=point)
        
        # 3. Print to terminal
        status = "🚨 ALERT!" if temp > 80 else "✅ Normal"
        print(f"{status}: {temp}°C - Saved to DB")
        
    except Exception as e:
        print(f"⚠️ Error saving data: {e}")

# Setup MQTT
mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="AI_Analyst_Final")
mqtt_client.on_connect = on_connect
mqtt_client.on_message = on_message

mqtt_client.connect(BROKER, PORT, 60)
mqtt_client.loop_forever()