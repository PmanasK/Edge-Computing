import pandas as pd
import socket
import json
from datetime import datetime
import time

class DesktopReceiver:
    def __init__(self):
        self.data_list = []
        
    def listen_edge(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.bind(('localhost', 5003))
        print("Desktop listening for edge data...")
        
        while True:
            try:
                data, addr = sock.recvfrom(1024)
                edge_data = json.loads(data.decode())
                
                # Extract torque data
                sensor_data = edge_data['sensor_data']
                processed_data = {
                    'Timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')[:-3],
                    'Torque': sensor_data['torque'],
                    'Unit': sensor_data['unit'],
                    'Latency (ms)': edge_data['latency_ms'],
                    'Device ID': edge_data['edge_id']
                }
                
                self.data_list.append(processed_data)
                print(f"Desktop received: {sensor_data['torque']:.3f} Nm")
                
                # Save every 50 records
                if len(self.data_list) % 50 == 0:
                    df = pd.DataFrame(self.data_list)
                    filename = f"torque_simple_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
                    df.to_excel(filename, index=False)
                    print(f"Saved {len(self.data_list)} records")
                    
            except Exception as e:
                print(f"Desktop error: {e}")
                time.sleep(1)

if __name__ == "__main__":
    receiver = DesktopReceiver()
    receiver.listen_edge()