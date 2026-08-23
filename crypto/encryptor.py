import base64
import json
import hashlib
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives import serialization
from cryptography.exceptions import InvalidSignature

class UAVGradientEncryptor:
    """Handles Ed25519 asymmetric key generation, weight signing, and bundle verification for ZeroTwin."""
    def __init__(self):
        # Generate fresh Ed25519 keypair for the UAV node
        self.private_key = Ed25519PrivateKey.generate()
        self.public_key = self.private_key.public_key()
        
    def get_public_key_hex(self):
        """Export public key as hex string for ledger identification."""
        pub_bytes = self.public_key.public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw
        )
        return pub_bytes.hex()

    def package_and_sign_weights(self, weights_dict, uav_id, round_num):
        """
        Serializes model weight tensors, signs them with the private key, 
        and creates an immutable cryptographic bundle for the DAG ledger.
        """
        # Convert numpy/tensor weights into a stable JSON byte string
        weights_serializable = {k: v.tolist() if hasattr(v, 'tolist') else v for k, v in weights_dict.items()}
        payload = {
            "uav_id": uav_id,
            "round": round_num,
            "weights": weights_serializable
        }
        payload_bytes = json.dumps(weights_serializable, sort_keys=True).encode('utf-8')
        
        # Sign payload using Ed25519 private key
        signature = self.private_key.sign(payload_bytes)
        
        # Compute SHA-256 hash of the payload to store lightweight reference on the DAG
        payload_hash = hashlib.sha256(payload_bytes).hexdigest()
        
        bundle = {
            "uav_id": uav_id,
            "round_num": round_num,
            "payload_hash": payload_hash,
            "signature_hex": signature.hex(),
            "public_key_hex": self.get_public_key_hex()
        }
        
        return bundle

    @staticmethod
    def verify_bundle(bundle, weights_dict):
        """Verifies a signed gradient bundle using the node's public key."""
        try:
            pub_bytes = bytes.fromhex(bundle["public_key_hex"])
            public_key = Ed25519PublicKey.from_public_bytes(pub_bytes)
            
            weights_serializable = {k: v.tolist() if hasattr(v, 'tolist') else v for k, v in weights_dict.items()}
            payload_bytes = json.dumps(weights_serializable, sort_keys=True).encode('utf-8')
            signature = bytes.fromhex(bundle["signature_hex"])
            
            # Verify signature (raises InvalidSignature if tampering occurs)
            public_key.verify(signature, payload_bytes)
            return True
        except (InvalidSignature, ValueError):
            return False

if __name__ == "__main__":
    print("[*] Initializing ZeroTwin Ed25519 Cryptographic Module...")
    encryptor = UAVGradientEncryptor()
    
    # Mock model weights (e.g., matching a few layer parameters)
    mock_weights = {"conv1.weight": [[0.1, -0.2], [0.3, 0.4]], "fc.bias": [0.01, -0.05]}
    
    # Package and sign
    signed_bundle = encryptor.package_and_sign_weights(mock_weights, uav_id=1, round_num=1)
    print(f"[✓] Generated Secure Gradient Bundle:")
    print(json.dumps(signed_bundle, indent=2))
    
    # Verify the bundle signature
    is_valid = UAVGradientEncryptor.verify_bundle(signed_bundle, mock_weights)
    print(f"\n[✓] Cryptographic Signature Verification Status: {'PASSED (Valid)' if is_valid else 'FAILED'}")