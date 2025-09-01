import time
import random
import json
import socket
from datetime import datetime

class TorqueSensor:
    def __init__(self, sensor_id="TORQUE_001"):
        self.sensor_id = sensor_id
        # Uncomment when real sensor is connected
        # import serial
        # self.serial_port = serial.Serial('COM3', 9600)
        
    def read_torque(self):
        # Real sensor code (commented for simulation)
        # data = self.serial_port.readline().decode().strip()
        # return float(data)
        
        # Simulation mode
        return round(random.uniform(-50.0, 50.0), 3)
    
    def send_to_edge(self, torque_value):
        data = {
            'sensor_id': self.sensor_id,
            'torque': torque_value,
            'timestamp': datetime.now().isoformat(),
            'unit': 'Nm'
        }
        
        try:
            # Send to edge device
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.sendto(json.dumps(data).encode(), ('localhost', 5001))
            sock.close()
            print(f"Sensor -> Edge: {torque_value:.3f} Nm")
        except:
            print(f"Edge offline, data: {torque_value:.3f} Nm")

if __name__ == "__main__":
    sensor = TorqueSensor()
    while True:
        torque = sensor.read_torque()
        sensor.send_to_edge(torque)
        time.sleep(0.1)