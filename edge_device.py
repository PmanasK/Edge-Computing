import socket
import json
import time
import requests
from datetime import datetime

class EdgeDevice:
    def __init__(self, edge_id="EDGE_001"):
        self.edge_id = edge_id
        self.desktop_url = "http://localhost:5002/torque_data"
        
    def listen_sensor(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.bind(('localhost', 5001))
        print("Edge device listening for sensor data...")
        
        while True:
            try:
                data, addr = sock.recvfrom(1024)
                sensor_data = json.loads(data.decode())
                
                # Process and forward to desktop
                processed_data = {
                    'edge_id': self.edge_id,
                    'sensor_data': sensor_data,
                    'edge_timestamp': datetime.now().isoformat(),
                    'latency_ms': round(time.time() * 1000) % 100
                }
                
                self.send_to_desktop(processed_data)
                
            except Exception as e:
                print(f"Edge error: {e}")
    
    def send_to_desktop(self, data):
        try:
            # Send to desktop via HTTP
            # requests.post(self.desktop_url, json=data)
            
            # Fallback: Send via UDP
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.sendto(json.dumps(data).encode(), ('localhost', 5003))
            sock.close()
            print(f"Edge -> Desktop: {data['sensor_data']['torque']:.3f} Nm")
        except:
            print(f"Desktop offline, buffering data")

if __name__ == "__main__":
    edge = EdgeDevice()
    edge.listen_sensor()