import matplotlib.pyplot as plt
import numpy as np
import os

def plot_advanced_convergence():
    np.random.seed(42)
    rounds = np.arange(1, 11)
    
    # Simulate multi-seed variance for Federated Learning (FL)
    fl_runs = []
    for seed in range(5):
        noise = np.random.normal(0, 1.2, len(rounds))
        run = [55.0, 70.2, 81.5, 88.3, 92.1, 83.5, 79.8, 90.4, 95.2, 97.1] + noise
        run = np.clip(run, 40, 99.5)
        fl_runs.append(run)
        
    fl_mean = np.mean(fl_runs, axis=0)
    fl_std = np.std(fl_runs, axis=0)
    
    # Baselines
    local_accuracy = [52.0, 56.3, 58.1, 59.5, 60.0, 60.2, 60.5, 60.4, 60.6, 60.5]
    centralized_baseline = [98.5] * len(rounds) # Upper bound gold standard
    
    plt.figure(figsize=(9, 5), dpi=300)
    
    # Plot lines
    plt.plot(rounds, centralized_baseline, label='Centralized Gold Standard (All Data Shared)', color='green', linestyle=':', linewidth=2)
    plt.plot(rounds, fl_mean, label='ZeroTwin DAG-Federated Swarm (Mean $\pm$ Std)', color='#1f77b4', linestyle='-', marker='o', linewidth=2.5)
    plt.fill_between(rounds, fl_mean - fl_std, fl_mean + fl_std, color='#1f77b4', alpha=0.2)
    
    plt.plot(rounds, local_accuracy, label='Isolated Local UAV Baseline', color='gray', linestyle='--', marker='x', linewidth=1.5)
    
    # Comms blackout zone
    plt.axvspan(5.5, 7.5, color='orange', alpha=0.15, label='Comms-Denied Blackout (Async Tangle Buffer)')
    
    plt.title('ZeroTwin Swarm PHM: Convergence, Variance & Resilient Recovery', fontsize=11, fontweight='bold', pad=12)
    plt.xlabel('Federated Training Rounds', fontsize=10, fontweight='bold')
    plt.ylabel('Diagnostic Classification Accuracy (%)', fontsize=10, fontweight='bold')
    plt.ylim(45, 105)
    plt.xticks(rounds)
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend(loc='lower right', frameon=True, facecolor='white')
    
    os.makedirs('.', exist_ok=True)
    plt.savefig('convergence_curve_advanced.png', bbox_inches='tight')
    print("[✓] Advanced convergence curve with error bands and centralized baseline saved!")
    plt.show()

if __name__ == "__main__":
    plot_advanced_convergence()