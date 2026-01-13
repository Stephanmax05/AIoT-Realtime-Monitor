# AIoT-Realtime-MonitorIndustrial AIoT Real-Time Monitoring Pipeline
This project is a full-stack Industrial Internet of Things (IIoT) pipeline designed to simulate, analyze, and visualize machine health data in real-time. It demonstrates a complete "Sensor-to-Dashboard" architecture using modern DevOps and Data Engineering tools.

🏗️ The Architecture
The system consists of five main layers working in harmony:

The Edge (Simulation): A Python-based sensor simulator that generates live temperature data with periodic "anomalies" (spikes) to mimic a failing industrial motor.

The Messenger (MQTT): An Eclipse Mosquitto broker that handles the high-speed messaging between the sensors and the analysts.

The Brain (AI Analyst): A real-time Python processor that subscribes to the data stream, performs threshold analysis to detect anomalies, and handles the database ingestion.

The Vault (Database): InfluxDB, a time-series database optimized for storing high-frequency sensor metrics.

The Vision (Dashboard): A Grafana dashboard that provides a live "Mission Control" view, featuring gauges that turn red during alerts and historical trend graphs.

🛠️ Tech Stack
Language: Python 3.12

Infrastructure: Docker & Docker Compose

Messaging: MQTT (Mosquitto)

Storage: InfluxDB 2.x (Flux Query Language)

Visualization: Grafana

⚡ Key Features
Containerized Infrastructure: The entire backend (Database, Broker, Visualization) launches with a single command using Docker.

Real-Time Anomaly Detection: The AI logic identifies temperature spikes above 80°C and triggers immediate alerts.

Live Visualization: Dynamic Grafana gauges and time-series plots that update every second.

Automated Data Pipeline: No manual data entry; data flows from the sensor to the database automatically
