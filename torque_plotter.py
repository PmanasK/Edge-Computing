import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import glob
import os

class TorquePlotter:
    def __init__(self, data_path="."):
        self.data_path = data_path
        self.usl = 50.0
        self.lsl = -50.0
        
    def calculate_cp_cpk(self, data):
        mean = np.mean(data)
        std = np.std(data, ddof=1)
        if std == 0:
            return float('inf'), float('inf')
        cp = (self.usl - self.lsl) / (6 * std)
        cpk = min((self.usl - mean) / (3 * std), (mean - self.lsl) / (3 * std))
        return cp, cpk
        
    def plot_cp_cpk_analysis(self):
        files = glob.glob(os.path.join(self.data_path, "torque_*.xlsx"))
        if not files:
            print("No files found")
            return
        
        all_cp_vals, all_cpk_vals, labels = [], [], []
        
        for file in files:
            df = pd.read_excel(file)
            torque_data = df['Torque'].values
            
            # Calculate Cp/Cpk for every 10 readings
            for i in range(0, len(torque_data), 10):
                batch = torque_data[i:i+10]
                if len(batch) >= 10:
                    cp, cpk = self.calculate_cp_cpk(batch)
                    all_cp_vals.append(cp)
                    all_cpk_vals.append(cpk)
                    labels.append(f"{os.path.basename(file).replace('.xlsx', '')}_batch{i//10+1}")
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(15, 8))
        
        ax1.plot(range(len(all_cp_vals)), all_cp_vals, 'o-', color='skyblue', markersize=4)
        ax1.axhline(y=1.33, color='red', linestyle='--', label='Target 1.33')
        ax1.set_title('Cp Values (Every 10 Readings)')
        ax1.set_ylabel('Cp')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        ax2.plot(range(len(all_cpk_vals)), all_cpk_vals, 'o-', color='lightcoral', markersize=4)
        ax2.axhline(y=1.33, color='red', linestyle='--', label='Target 1.33')
        ax2.set_title('Cpk Values (Every 10 Readings)')
        ax2.set_ylabel('Cpk')
        ax2.set_xlabel('Batch Number')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    plotter = TorquePlotter()
    plotter.plot_cp_cpk_analysis()