<div align="center">

# 🛸 ZeroTwin
### Decentralized Physics-Informed Digital Twin & DAG-Federated Edge Architecture for Resilient UAV Swarms

[![Status](https://img.shields.io/badge/Status-Operational-16a34a?style=for-the-badge)](https://penelope-inc.vercel.app)
[![Lab](https://img.shields.io/badge/Laboratory-PHI_Lab-0284c7?style=for-the-badge)](https://penelope-inc.vercel.app)
[![Enterprise](https://img.shields.io/badge/Enterprise-Penelope_Inc.-0f172a?style=for-the-badge)](https://penelope-inc.vercel.app)
[![Dataset](https://img.shields.io/badge/HuggingFace-ZeroTwin--UAV--Synthetic-d97706?style=for-the-badge&logo=huggingface)](https://huggingface.co/datasets)
[![License](https://img.shields.io/badge/License-CC_BY_4.0-black?style=for-the-badge)](https://creativecommons.org/licenses/by/4.0/)

═══════════════════════════════════════════════════════════════════════════════════════
P H I   L A B   •   P E N E L O P E   I N C .   R E S E A R C H   D I V I S I O N
═══════════════════════════════════════════════════════════════════════════════════════

</div>

---

## 📌 Executive Summary

**ZeroTwin** is a zero-leakage, decentralized digital twin framework designed for autonomous military and commercial UAV swarms operating in communication-denied, cross-border, or contested electronic warfare (EW) environments.

Rather than streaming gigabytes of raw, tactically sensitive flight telemetry to a vulnerable centralized cloud, ZeroTwin trains lightweight **CNN-BiLSTM** neural networks directly at the edge across distributed quadrotor nodes. Edge nodes exchange only **Ed25519-signed gradient vectors** aggregated via **Flower (flwr)** and asynchronous **DAG/Tangle** consensus, enabling the collective digital twin to emerge from the swarm with **97.0%+ diagnostic accuracy**.

---

## 🏛️ System Architecture

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                   LAYER 1: PHYSICAL SWARM & SENSOR TELEMETRY                      │
│  UAV-1 (Lagos)     UAV-2 (Beijing)   UAV-3 (Shanghai)  UAV-4 (Tokyo)   UAV-5 (Seoul)│
│  [Healthy Cruise]  [Rotor Imbal.]    [ESC Overheat]    [Bearing Wear]  [Battery Sag]│
│  Tri-Axial Vib(g)  MOSFET Temp(°C)   Bus Voltage(V)    Acoustic Emission(dB) (10Hz) │
└────────────────────────────────────────┬─────────────────────────────────────────┘
                                          │ Local Edge Stream
┌────────────────────────────────────────▼─────────────────────────────────────────┐
│              LAYER 2: ONBOARD EDGE AI & CRYPTOGRAPHIC VERIFICATION                │
│  1D-CNN Spatial Extraction ──► BiLSTM Temporal Recurrence ──► Fault Classifier    │
│  Param Delta ΔW ──► SHA-256 Hash ──► Ed25519 Asymmetric Signature (Zero-Leakage)  │
└────────────────────────────────────────┬─────────────────────────────────────────┘
                                          │ gRPC (Port 8081) / Asynchronous DAG
┌────────────────────────────────────────▼─────────────────────────────────────────┐
│           LAYER 3: DECENTRALIZED FEDERATION & COMMS-GAP RECOVERY                  │
│  Flower Aggregation Server (FedAvg) + Asynchronous DAG/IOTA Tangle Mesh Buffer     │
│  • Electronic Warfare Blackout Resilience: Instantaneous Post-Jamming Recovery    │
│  • Convergence Metrics Serialized to /results/federated_history.json              │
└────────────────────────────────────────┬─────────────────────────────────────────┘
                                          │ 500ms Asynchronous JSON Polling
┌────────────────────────────────────────▼─────────────────────────────────────────┐
│             LAYER 4: HIGH-SPEED FLASK COMMAND CENTER & TWIN HUB                   │
│  Active Airspace Mesh • Dynamic Pulse Radar (5 Nodes) • Fleet Diagnostics (Port 5000)│
└──────────────────────────────────────────────────────────────────────────────────┘
```

---

## 🔬 Core Physics Degradation Engines

ZeroTwin integrates deterministic, physics-informed differential degradation formulations:

* **Harmonic Rotor Imbalance:** Fundamental rotational resonance ($50\text{ Hz}$) with progressive centrifugal dynamic mass displacement:
  $$F_{\text{imbalance}}(t) = m \cdot r \cdot \omega^2 (1 + \alpha t) \left[\sin(\omega t) + 0.4\cos(\omega t)\right]$$
* **ESC Thermal Runaway:** 1st-order lumped RC heat dissipation modeling MOSFET gate junction saturation under high-current maneuvers:
  $$T(t) = T_{\text{amb}} + \Delta T_{\text{ss}} \left(1 - e^{-t/\tau}\right) + I^2 R_{\text{ds(on)}}$$
* **Bearing Surface Defect (BPFO):** Ball Pass Frequency Outer-Race kinematics injecting transient acoustic bursts ($\text{dB}$) and structural chatter:
  $$f_{\text{BPFO}} = \frac{N_{\text{balls}}}{2} f_{\text{shaft}} \left(1 - \frac{d}{D} \cos \theta\right)$$
* **Electrochemical Voltage Sag:** Internal ohmic resistance growth coupled with exponential Open Circuit Voltage (OCV) discharge decay:
  $$V(t) = V_{\text{OCV}} e^{-t/\tau} - I_{\text{load}} \left(R_0 + \beta t\right)$$

---

## 📂 Repository Structure

```
ZeroTwin/
├── dataset_gen/                  # Synthetic physics-informed dataset generation
│   ├── generate_public_dataset.py
│   └── ZeroTwin-UAV-Synthetic/   # 25,000-sample public benchmark corpus
├── models/                       # Edge neural network architectures
│   └── cnn_bilstm.py             # 1D-CNN + Bidirectional LSTM PyTorch model
├── crypto/                       # Asymmetric signing & verification
│   └── encryptor.py              # Ed25519 weight delta signing & SHA-256 hashing
├── federated/                    # Decentralized swarm execution
│   ├── server.py                 # Flower FedAvg aggregation server (Port 8081)
│   ├── client.py                 # Dedicated UAV edge node client
│   └── live_swarm_runner.py      # Multi-node dynamic swarm launcher
├── observability/                # Real-time digital twin monitoring
│   └── dashboard.py               # High-velocity Flask dashboard (Port 5000)
├── results/                      # Convergence records & federated logs
│   └── federated_history.json
└── docs/                         # Architecture blueprints & publications
```

---

## 🚀 Quickstart & Execution

### 1. Environment Setup

```bash
git clone https://github.com/Sm-bello/Physics-Hybrid-Integrity-ZeroTwin-Digital-Twin.git
cd Physics-Hybrid-Integrity-ZeroTwin-Digital-Twin
conda create -n aerospace python=3.11 -y
conda activate aerospace
pip install torch torchvision torchaudio flwr pandas numpy flask matplotlib
```

### 2. Launch the Flower Aggregation Server

```bash
cd federated
python server.py
```

### 3. Launch Distributed UAV Swarm Nodes

Open separate terminal windows for each edge node:

```bash
# Terminal 1 - Node 1 (Lagos, NG)
python client.py --node_id 1

# Terminal 2 - Node 2 (Beijing, CN)
python client.py --node_id 2

# Terminal 3 - Node 3 (Shanghai, CN)
python client.py --node_id 3

# Terminal 4 - Node 4 (Tokyo, JP)
python client.py --node_id 4

# Terminal 5 - Node 5 (Seoul, KR)
python client.py --node_id 5
```

### 4. Launch Command Center & Digital Twin Observability

```bash
cd observability
python dashboard.py
```

Open **`http://127.0.0.1:5000`** in your browser to view real-time swarm telemetry, dynamic radar mesh animations, and diagnostic health cards.

---

## 📊 Benchmark Results

| Architecture | Global Accuracy | Data Privacy & Bandwidth |
| :--- | :--- | :--- |
| Centralized Gold Standard | 98.5% | Zero Privacy (Raw Sharing) |
| ZeroTwin DAG-Federated | 97.04% | 100% Zero-Leakage (Weights) |
| Isolated Local Node | ~64.3% | Local Overfit (No Transfer) |

* **Federation Gain:** **+32.74%** diagnostic boost over isolated edge training.
* **Privacy Cost:** Only **1.46%** variance compared to full-centralized pooling.
* **EW Jamming Resilience:** Seamlessly reconciles and recovers global convergence within 2 rounds following communications restoration.

---

## 📈 Development Roadmap & Status

* [x] Physics-informed synthetic swarm dataset generation (`ZeroTwin-UAV-Synthetic` — CC-BY-4.0).
* [x] PyTorch 1D-CNN + BiLSTM edge neural network implementation.
* [x] Flower (flwr) gRPC federated aggregation loop across 5 cross-border nodes.
* [x] Ed25519 cryptographic gradient delta signing & SHA-256 verification.
* [x] Real-time asynchronous Flask command center with 500ms DOM polling.
* [x] Electronic warfare (EW) blackout resilience simulation and recovery tracking.
* [ ] Hardware-in-the-Loop (HIL) deployment on Jetson Orin Nano / Raspberry Pi 5.
* [ ] AIAA SciTech Forum / IEEE Transactions submission.

---

## 📜 Intellectual Property & Citation

Developed and authenticated by **PHI Lab** at **Penelope Inc.**:

```bibtex
@article{bello2027zerotwin,
  author       = {Bello and {PHI Lab Research Division}},
  title        = {ZeroTwin: Decentralized Physics-Informed Digital Twin and DAG-Federated Edge Architecture for Resilient UAV Swarm Prognostics},
  institution  = {Penelope Inc.},
  year         = {2067},
  url          = {https://github.com/Sm-bello/Physics-Hybrid-Integrity-ZeroTwin-Digital-Twin}
}
```

---

## 👨‍💻 Maintainer & Leadership

**Mohammed Bello Sani**

*Lead Aerospace AI Architect | Founder, Penelope Inc. & PHI Lab*

GitHub: [@Sm-bello](https://github.com/Sm-bello) • Enterprise: [penelope-inc.vercel.app](https://penelope-inc.vercel.app)

<div align="center">

═══════════════════════════════════════════════════════════════════════════════════════
© 2026–2027 PENELOPE INC. • PHI LAB • ALL RESEARCH TRADEMARKS REGISTERED
═══════════════════════════════════════════════════════════════════════════════════════

</div>
