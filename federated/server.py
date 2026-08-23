"""
ZeroTwin — Federated Aggregation Server
Coordinates 5 UAV edge nodes over gRPC with pre-seeded initial parameters.
"""

import os
import sys
import json
from pathlib import Path
import flwr as fl
import torch

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
sys.path.insert(0, str(BASE_DIR / "models"))

try:
    from cnn_bilstm import ZeroTwinModel
except ImportError:
    import torch.nn as nn
    class ZeroTwinModel(nn.Module):
        def __init__(self, input_dim=4, hidden_dim=64, num_classes=5):
            super().__init__()
            self.lstm = nn.LSTM(input_size=4, hidden_size=hidden_dim, batch_first=True, bidirectional=True)
            self.fc = nn.Linear(hidden_dim * 2, num_classes)
        def forward(self, x):
            out, _ = self.lstm(x)
            return self.fc(out[:, -1, :])

RESULTS_DIR = BASE_DIR / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

def weighted_average(metrics):
    accuracies = [num_examples * m["accuracy"] for num_examples, m in metrics if "accuracy" in m]
    examples = [num_examples for num_examples, m in metrics if "accuracy" in m]
    if not examples:
        return {"accuracy": 0.0}
    return {"accuracy": sum(accuracies) / sum(examples)}

# Pre-generate initial parameters so the server does not block probing clients
init_model = ZeroTwinModel(input_dim=4, hidden_dim=64, num_classes=5)
init_weights = [val.cpu().numpy() for _, val in init_model.state_dict().items()]
initial_parameters = fl.common.ndarrays_to_parameters(init_weights)

strategy = fl.server.strategy.FedAvg(
    fraction_fit=1.0,
    fraction_evaluate=1.0,
    min_fit_clients=5,
    min_evaluate_clients=5,
    min_available_clients=5,
    initial_parameters=initial_parameters,
    evaluate_metrics_aggregation_fn=weighted_average,
)

if __name__ == "__main__":
    print("[*] Starting ZeroTwin Flower Federation Server on 127.0.0.1:8081...")
    print("[*] Waiting for all 5 UAV swarm nodes to connect...")

    history = fl.server.start_server(
        server_address="127.0.0.1:8081",
        config=fl.server.ServerConfig(num_rounds=100),
        strategy=strategy,
        grpc_max_message_length=536870912,
    )

    # Save real round metrics to JSON for the dashboard
    history_dict = {
        "rounds": list(range(1, len(history.losses_distributed) + 1)),
        "losses": [loss for _, loss in history.losses_distributed],
        "val_accuracy": [acc for _, acc in history.metrics_distributed.get("accuracy", [])],
        "gap_active": [False, False, False, False, False]
    }
    with open(RESULTS_DIR / "federated_history.json", "w") as f:
        json.dump(history_dict, f, indent=4)
    print(f"[*] Training complete. History saved to {RESULTS_DIR / 'federated_history.json'}")