<div align="center">

# 🛸 ZeroTwin

### DAG-Federated Digital Twin for Privacy-Preserving UAV Swarm PHM

[![Status](https://img.shields.io/badge/Status-In_Progress-orange?style=flat-square)](.)
[![Stack](https://img.shields.io/badge/Stack-Python_|_Flower_|_PyTorch_|_IOTA_DAG-blue?style=flat-square)](.)
[![Domain](https://img.shields.io/badge/Domain-UAV_Swarms_|_Federated_Learning_|_PHM-teal?style=flat-square)](.)
[![Author](https://img.shields.io/badge/Author-Sm--bello-black?style=flat-square)](https://github.com/Sm-bello)

</div>

---

## What This Is

**ZeroTwin** is a decentralized federated learning framework where UAV swarms operating in geographically or politically separated zones train local PHM models and share only encrypted gradients via a **DAG (Directed Acyclic Graph) ledger** — enabling collective swarm health intelligence without a central server, without exposing flight paths, and without requiring constant connectivity.

> *A collective digital twin that emerges from the swarm — not imposed upon it.*

---

## The Three-Layer Problem

| Layer | Existing Problem | ZeroTwin Solution |
|---|---|---|
| **Data Sovereignty** | Cross-border UAV operators won't share raw telemetry | FL shares only model gradients, never raw data |
| **Infrastructure** | Cloud-based twins fail in GNSS-denied/contested airspace | DAG ledger runs peer-to-peer, no central server |
| **PHM** | Swarm health monitoring is centralized and single-platform | Each drone trains locally; collective twin emerges from aggregated weights |

---

## Architecture

```
┌──────────────────────────────────────────────────────────┐
│                    SWARM ZONE A (Nigeria)                 │
│  UAV-1 ──► Local CNN/BiLSTM ──► Gradient Δw₁            │
│  UAV-2 ──► Local CNN/BiLSTM ──► Gradient Δw₂            │
│  UAV-3 ──► Local CNN/BiLSTM ──► Gradient Δw₃            │
│                      │                                    │
│              DAG Node (Zone A)                           │
└──────────────────────┬───────────────────────────────────┘
                       │  Encrypted gradient bundle
                       │  (Ed25519 + zero-knowledge proof)
┌──────────────────────▼───────────────────────────────────┐
│                    SWARM ZONE B (China)                   │
│              DAG Node (Zone B)                           │
│  UAV-4 ──► Local model ◄── aggregated Δw (FedAvg)       │
│  UAV-5 ──► Local model ◄── aggregated Δw                │
└──────────────────────────────────────────────────────────┘

Collective Digital Twin = Aggregated global model state
                          stored as DAG transaction graph
```

**Why DAG over blockchain:** No mining, no block time, no throughput ceiling. IOTA's Tangle handles IoT-scale 10Hz telemetry from 50+ drones where any blockchain would choke.

**Why FL over raw sharing:** Gradient tensors are ~100KB per round. Raw telemetry from 10 UAVs for 1 hour is gigabytes. And gradients don't reveal flight paths — this is the privacy guarantee.

---

## Tech Stack

| Tool | Role |
|---|---|
| `Flower (flwr)` | Federated learning orchestration (~50 lines for FedAvg) |
| `PyTorch + CNN-BiLSTM` | Local PHM model per drone |
| `IOTA Tangle / Hedera` | DAG ledger for gradient exchange |
| `Python` | Synthetic UAV health dataset generation |
| `Ed25519` | Gradient bundle encryption |
| `TimescaleDB + Grafana` | Swarm health observability dashboard |

---

## Project Structure

```
ZeroTwin/
├── swarm_sim/          # Virtual UAV fleet simulation (5–10 agents)
├── dataset_gen/        # Synthetic rotor/ESC fault data generator
├── federated/          # FedAvg implementation (Flower framework)
├── dag_layer/          # DAG gossip protocol simulation / IOTA mock
├── crypto/             # Ed25519 gradient encryption
├── observability/      # TimescaleDB + Grafana swarm dashboard
├── results/            # Convergence curves, accuracy comparisons
├── notebooks/          # FL round experiments
└── docs/               # Architecture notes, privacy analysis
```

---

## The Key Result Figure

A convergence curve showing:

```
Local-only model accuracy    ─────────────────────────
FL-aggregated model accuracy ══════════════════════════  (higher)
                                         │
                                  comms-denied gap
                                  injected here → recovery shown
```

This single figure **is** the contribution.

---

## Fault Classes (MVP)

| System | Fault |
|---|---|
| Rotor | Imbalance, blade damage |
| ESC | Current spike, thermal overload |
| Bearing | Wear, contamination |
| Battery | Voltage sag, cell fault |

---

## Status

- [ ] Synthetic UAV health dataset (5 fault classes, 3,000–5,000 samples)
- [ ] FedAvg loop — 5 virtual clients (Flower)
- [ ] Convergence curve with comms-denial gap
- [ ] DAG gossip protocol simulation
- [ ] Ed25519 gradient encryption
- [ ] Cross-zone (Nigeria ↔ China) scenario demonstration
- [ ] Grafana swarm health dashboard
- [ ] AIAA SciTech 2027 abstract / MDPI Drones submission

---

## Target Publications

- **MDPI Drones** — Primary (fast review, ~4.4 IF, strong UAV PHM community)
- **AIAA SciTech Forum 2027** — Abstract deadline May 21, 2026
- **IEEE Transactions on Intelligent Transportation Systems** — Extended version

---

## Relevance

- 🇨🇳 China's **Low-Altitude Economy** policy: UAV swarm management at national scale
- 🇳🇬 Nigeria agriculture and last-mile delivery UAV corridors
- 🌍 **Digital Silk Road** — Nigeria–China cross-border UAV data sovereignty

---

## Author

**Bello** | Aerospace & AI Engineer | [@Sm-bello](https://github.com/Sm-bello)

*Part of the PHI Research Portfolio — physics-informed AI for advanced aerospace systems.*
