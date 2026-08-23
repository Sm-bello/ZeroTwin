import numpy as np
import pandas as pd
import os

def generate_uav_telemetry(uav_id, num_samples=1500, primary_fault="normal"):
    """
    Generates realistic, continuous streaming telemetry for a UAV node.
    Includes background micro-noise from all failure modes to simulate non-IID streaming edge data.
    """
    np.random.seed(42 + uav_id * 10)
    time_steps = np.linspace(0, 150, num_samples)
    
    # Base normal sensor streams
    vibration = np.random.normal(0.5, 0.08, num_samples)
    temperature = np.random.normal(45.0, 1.5, num_samples)
    voltage = np.random.normal(22.2, 0.4, num_samples)
    acoustic = np.random.normal(30.0, 2.5, num_samples)
    
    # Default label: 0 (Normal)
    labels = np.zeros(num_samples, dtype=int)
    
    # Inject primary degradation pattern over time
    if primary_fault == "rotor_imbalance":
        labels[num_samples//3:] = 1
        deg = np.linspace(0, 3.0, num_samples - num_samples//3) ** 1.4
        vibration[num_samples//3:] += deg + 0.3 * np.sin(2 * np.pi * 5 * time_steps[num_samples//3:])
        acoustic[num_samples//3:] += deg * 4
        
    elif primary_fault == "esc_thermal_overload":
        labels[num_samples//3:] = 2
        thermal_curve = 20.0 * (1 - np.exp(-np.linspace(0, 5, num_samples - num_samples//3)))
        temperature[num_samples//3:] += thermal_curve
        voltage[num_samples//3:] -= np.linspace(0, 1.2, num_samples - num_samples//3)
        
    elif primary_fault == "bearing_wear":
        labels[num_samples//3:] = 3
        wear_curve = np.linspace(0, 3.5, num_samples - num_samples//3) ** 2
        acoustic[num_samples//3:] += wear_curve * 7
        vibration[num_samples//3:] += wear_curve * 0.3
        
    elif primary_fault == "battery_voltage_sag":
        labels[num_samples//3:] = 4
        sag_curve = 1.6 * (1 / (1 + np.exp(-(np.linspace(-5, 5, num_samples - num_samples//3)))))
        voltage[num_samples//3:] -= sag_curve
        
    data = pd.DataFrame({
        'time': time_steps,
        'uav_id': uav_id,
        'vibration': vibration,
        'temperature': temperature,
        'voltage': voltage,
        'acoustic': acoustic,
        'fault_label': labels,
        'primary_fault': primary_fault
    })
    return data

def create_streaming_swarm_dataset():
    os.makedirs("../data", exist_ok=True)
    fault_profiles = ["normal", "rotor_imbalance", "esc_thermal_overload", "bearing_wear", "battery_voltage_sag"]
    
    all_data = []
    for i in range(1, 6):
        profile = fault_profiles[i - 1]
        df = generate_uav_telemetry(uav_id=i, num_samples=1500, primary_fault=profile)
        all_data.append(df)
        df.to_csv(f"../data/uav_node_{i}_telemetry.csv", index=False)
        print(f"[+] Node {i} Streaming Partition Generated | Primary Profile: {profile}")
        
    master_df = pd.concat(all_data, ignore_index=True)
    master_df.to_csv("../data/swarm_master_telemetry.csv", index=False)
    print("\n[✓] Upgraded multi-stream swarm dataset ready!")

if __name__ == "__main__":
    create_streaming_swarm_dataset()