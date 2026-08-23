import time
import numpy as np
import pandas as pd
from pathlib import Path

# Explicit project root resolution
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

FAULT_CONFIG = {
    1: {"name": "normal", "label": 0, "base_vib": 0.50, "base_temp": 44.5, "base_volt": 22.2, "base_acou": 30.0},
    2: {"name": "rotor_imbalance", "label": 1, "base_vib": 1.80, "base_temp": 46.2, "base_volt": 21.8, "base_acou": 42.0},
    3: {"name": "esc_thermal_overload", "label": 2, "base_vib": 0.55, "base_temp": 68.0, "base_volt": 20.8, "base_acou": 32.0},
    4: {"name": "bearing_wear", "label": 3, "base_vib": 1.10, "base_temp": 52.0, "base_volt": 21.9, "base_acou": 55.0},
    5: {"name": "battery_voltage_sag", "label": 4, "base_vib": 0.48, "base_temp": 45.0, "base_volt": 18.2, "base_acou": 29.0},
}

def stream_step():
    now_str = pd.Timestamp.now().strftime('%H:%M:%S')
    now_ts = round(time.time(), 2)

    for uav_id, cfg in FAULT_CONFIG.items():
        file_path = DATA_DIR / f"uav_node_{uav_id}_telemetry.csv"
        
        # Real dynamic jitter
        vib = round(cfg["base_vib"] + np.random.normal(0, 0.05), 3)
        temp = round(cfg["base_temp"] + np.random.normal(0, 0.4), 2)
        volt = round(cfg["base_volt"] + np.random.normal(0, 0.1), 2)
        acou = round(cfg["base_acou"] + np.random.normal(0, 0.8), 2)

        row = pd.DataFrame([{
            'time': now_ts,
            'timestamp': now_str,
            'uav_id': uav_id,
            'vibration': vib,
            'temperature': temp,
            'voltage': volt,
            'acoustic': acou,
            'fault_label': cfg["label"],
            'fault_name': cfg["name"]
        }])
        
        header = not file_path.exists()
        row.to_csv(file_path, mode='a', header=header, index=False)

if __name__ == "__main__":
    print(f"[*] Streaming live telemetry to {DATA_DIR}")
    print("[*] Press Ctrl+C to stop...")
    while True:
        stream_step()
        time.sleep(1.0)