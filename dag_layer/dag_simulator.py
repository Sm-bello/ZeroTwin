import time
import random
import hashlib
import json
import os

class DAGNodeTx:
    """Represents a single gradient bundle transaction on the ZeroTwin Tangle DAG."""
    def __init__(self, uav_id, round_num, encrypted_weights_hash, parents):
        self.uav_id = uav_id
        self.round_num = round_num
        self.timestamp = time.time()
        self.payload_hash = encrypted_weights_hash
        self.parents = parents # List of two previous transaction hashes approved by this tx (Tip Selection)
        self.tx_id = self._compute_tx_id()
        
    def _compute_tx_id(self):
        raw_data = f"{self.uav_id}:{self.round_num}:{self.timestamp}:{self.payload_hash}:{str(self.parents)}"
        return hashlib.sha256(raw_data.encode()).hexdigest()[:16]

class ZeroTwinTangleDAG:
    """Simulates an asynchronous DAG ledger where UAV nodes tip-select and attach gradient bundles."""
    def __init__(self):
        self.ledger = {} # Dictionary mapping tx_id to DAGNodeTx
        # Genesis transaction to bootstrap the DAG
        genesis = DAGNodeTx(uav_id=0, round_num=0, encrypted_weights_hash="GENESIS_BLOCK_ZERO_TWIN", parents=[])
        self.ledger[genesis.tx_id] = genesis
        self.tips = [genesis.tx_id]
        
    def get_tips(self):
        """MCMC (Markov Chain Monte Carlo) tip selection mock: picks 2 unreferenced transaction tips."""
        if len(self.tips) >= 2:
            return random.sample(self.tips, 2)
        elif len(self.tips) == 1:
            return [self.tips[0], self.tips[0]]
        else:
            # Fallback to genesis if tips list is empty
            genesis_id = list(self.ledger.keys())[0]
            return [genesis_id, genesis_id]

    def add_gradient_bundle(self, uav_id, round_num, weights_hash):
        """Attaches a new UAV gradient bundle to the DAG by approving 2 existing tips."""
        parents = self.get_tips()
        new_tx = DAGNodeTx(uav_id=uav_id, round_num=round_num, encrypted_weights_hash=weights_hash, parents=parents)
        
        # Add to ledger
        self.ledger[new_tx.tx_id] = new_tx
        
        # Update tips: remove approved parents, add new tx as a tip
        for p in parents:
            if p in self.tips:
                self.tips.remove(p)
        self.tips.append(new_tx.tx_id)
        
        print(f"[DAG Tangle] UAV-{uav_id} attached Bundle {new_tx.tx_id} | Approved Parents: {[p[:6] for p in parents]}")
        return new_tx.tx_id

if __name__ == "__main__":
    print("[*] Initializing ZeroTwin IOTA Tangle DAG Simulation...")
    tangle = ZeroTwinTangleDAG()
    
    # Simulate 5 UAV nodes publishing their round 1 encrypted weight updates onto the DAG
    mock_weights_hashes = [hashlib.sha256(f"weights_uav_{i}".encode()).hexdigest() for i in range(1, 6)]
    
    for i in range(1, 6):
        tangle.add_gradient_bundle(uav_id=i, round_num=1, weights_hash=mock_weights_hashes[i-1])
        
    print(f"\n[✓] DAG Simulation complete! Total transactions on Tangle ledger: {len(tangle.ledger)}")
    print(f"[✓] Current active tips for next consensus round: {[t[:6] for t in tangle.tips]}")