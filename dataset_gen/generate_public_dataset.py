"""
ZeroTwin-UAV-Synthetic: Physics-Informed Multi-UAV Fault Dataset
===============================================================
5 UAV nodes | 4 sensor channels | 5 fault classes | 10 Hz sampling
Degradation physics: RC thermal, exponential decay, harmonic growth, BPFO

License: CC-BY-4.0
Citation: Bello et al., ZeroTwin: DAG-Federated PHM for UAV Swarms, 2027
"""

import numpy as np
import pandas as pd
from pathlib import Path
import json

# ============================================================
# PHYSICS MODELS (Pure Scalar Math)
# ============================================================

class RotorImbalance:
    """Harmonic vibration growth: A(t) = A0 * (1 + alpha * t)"""
    @staticmethod
    def inject(vibration, t, severity=1.0):
        alpha = 0.05 * severity
        A = 0.1 * (1.0 + alpha * t)
        vibration += A * np.sin(2 * np.pi * 50 * t)
        vibration += A * 0.4 * np.cos(2 * np.pi * 50 * t)
        return float(vibration)

class ESCThermal:
    """RC thermal model: T(t) = T_amb + (T_ss - T_amb) * (1 - exp(-t/tau))"""
    @staticmethod
    def inject(temperature, t, severity=1.0):
        T_amb, T_ss, tau = 30.0, 30.0 + 60.0 * severity, 120.0 / severity
        temperature += (T_ss - T_amb) * (1.0 - np.exp(-t / tau))
        return float(temperature)

class BearingWear:
    """BPFO high-frequency defect + friction heating"""
    @staticmethod
    def inject(vibration, acoustic, t, severity=1.0):
        f_shaft, n_balls = 50.0, 8
        bpfo = (n_balls / 2.0) * f_shaft * (1.0 - 0.2)
        A = 0.02 * severity * (1.0 + 0.1 * t)
        vibration += A * np.sin(2 * np.pi * bpfo * t)
        acoustic += A * 8.0
        return float(vibration), float(acoustic)

class BatterySag:
    """Exponential OCV decay + growing internal resistance"""
    @staticmethod
    def inject(voltage, temperature, current, t, severity=1.0):
        tau = 300.0 / severity
        V_ocv = 16.8 * np.exp(-t / tau)
        R_int = 0.05 + 0.01 * severity * t
        new_voltage = V_ocv - current * R_int
        new_temperature = temperature + 5.0 * severity * (1.0 - np.exp(-t / 100.0))
        return float(new_voltage), float(new_temperature)

# ============================================================
# DATASET GENERATOR
# ============================================================

def generate_node(uav_id, n_samples=5000, fs=10.0, seed=None):
    rng = np.random.RandomState(seed or (42 + uav_id))
    dt = 1.0 / fs
    t = np.arange(n_samples) * dt
    
    # Base healthy signals
    vibration = rng.normal(0.5, 0.05, n_samples)
    temperature = rng.normal(45.0, 1.2, n_samples)
    voltage = rng.normal(22.2, 0.3, n_samples)
    acoustic = rng.normal(30.0, 2.0, n_samples)
    
    # Fault assignment (primary bias + transient others)
    fault_types = ["normal", "rotor_imbalance", "esc_thermal", "bearing_wear", "battery_sag"]
    primary = fault_types[uav_id - 1]
    
    labels = np.zeros(n_samples, dtype=int)
    names = np.full(n_samples, "normal", dtype=object)
    
    # Assign faults with temporal persistence
    i = 0
    while i < n_samples:
        p = [0.6 if f == primary else 0.1 for f in fault_types]
        fault = rng.choice(fault_types, p=p)
        dur = rng.randint(50, 200)
        end = min(i + dur, n_samples)
        labels[i:end] = fault_types.index(fault)
        names[i:end] = fault
        i = end
    
    # Apply physics row-by-row
    for i in range(n_samples):
        ft = names[i]
        curr_t = float(t[i])
        if ft == "rotor_imbalance":
            vibration[i] = RotorImbalance.inject(vibration[i], curr_t)
        elif ft == "esc_thermal":
            temperature[i] = ESCThermal.inject(temperature[i], curr_t)
        elif ft == "bearing_wear":
            vibration[i], acoustic[i] = BearingWear.inject(vibration[i], acoustic[i], curr_t)
        elif ft == "battery_sag":
            voltage[i], temperature[i] = BatterySag.inject(
                float(voltage[i]), float(temperature[i]), 15.0, curr_t
            )
    
    df = pd.DataFrame({
        'timestamp': np.round(t, 3),
        'uav_id': uav_id,
        'vibration_g': np.round(vibration, 4),
        'temperature_c': np.round(temperature, 2),
        'voltage_v': np.round(voltage, 3),
        'acoustic_db': np.round(acoustic, 2),
        'fault_label': labels,
        'fault_name': names
    })
    
    return df

def create_dataset(output_dir="ZeroTwin-UAV-Synthetic", n_samples=5000):
    """Generate and save the full public dataset."""
    out = Path(__file__).resolve().parent / output_dir
    out.mkdir(parents=True, exist_ok=True)
    
    all_data = []
    for uav_id in range(1, 6):
        df = generate_node(uav_id, n_samples=n_samples, seed=(42 + uav_id))
        df.to_csv(out / f"uav_node_{uav_id}.csv", index=False)
        all_data.append(df)
        dist = df['fault_label'].value_counts().sort_index().to_dict()
        print(f"[+] UAV-{uav_id} generated | n={len(df)} | dist={dist}")
    
    # Master file
    master = pd.concat(all_data, ignore_index=True)
    master.to_csv(out / "master.csv", index=False)
    
    # Datasheet
    datasheet = {
        "dataset_name": "ZeroTwin-UAV-Synthetic",
        "version": "1.0.0",
        "n_nodes": 5,
        "samples_per_node": n_samples,
        "total_samples": len(master),
        "sampling_rate_hz": 10.0,
        "duration_minutes_per_node": n_samples / 10 / 60,
        "sensors": ["vibration_g", "temperature_c", "voltage_v", "acoustic_db"],
        "fault_classes": {
            0: "normal",
            1: "rotor_imbalance",
            2: "esc_thermal",
            3: "bearing_wear",
            4: "battery_sag"
        },
        "physics_models": {
            "rotor_imbalance": "Harmonic amplitude growth A(t) = A0(1 + alpha*t)",
            "esc_thermal": "RC thermal model T(t) = T_amb + (T_ss - T_amb)(1 - exp(-t/tau))",
            "bearing_wear": "BPFO high-frequency defect + friction heating",
            "battery_sag": "Exponential OCV decay + linear R_int growth"
        },
        "license": "CC-BY-4.0",
        "citation": "Bello et al., ZeroTwin: DAG-Federated PHM for UAV Swarms, 2027"
    }
    
    with open(out / "datasheet.json", "w") as f:
        json.dump(datasheet, f, indent=2)
    
    print(f"\n[✓] Dataset successfully generated at: {out}")
    print(f"    Total: {len(master):,} samples across 5 UAVs")
    print(f"    Duration: {n_samples/10/60:.1f} minutes per UAV at 10Hz")

if __name__ == "__main__":
    create_dataset()