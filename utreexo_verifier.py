"""
ChainSentry v2.0.0: Utreexo Compact Accumulator Verifier
Research Notes: Verifying UTXO existence against compact Merkle forest roots
without maintaining a multi-gigabyte local state database.
"""
import hashlib

def verify_utreexo_proof(utxo_hash: str, sibling_hashes: list, expected_root: str) -> bool:
    print(f"🌲 Verifying Utreexo inclusion proof for UTXO {utxo_hash[:12]}...")
    current_hash = utxo_hash
    for sibling in sibling_hashes:
        combined = (current_hash + sibling).encode()
        current_hash = hashlib.sha256(combined).hexdigest()
        
    is_valid = (current_hash == expected_root)
    print(f" -> Computed Forest Root: {current_hash[:16]}...")
    print(f"✅ Proof Valid: {is_valid}")
    return is_valid

if __name__ == "__main__":
    leaf = hashlib.sha256(b"txid_001:0").hexdigest()
    sib = hashlib.sha256(b"txid_002:1").hexdigest()
    root = hashlib.sha256((leaf + sib).encode()).hexdigest()
    verify_utreexo_proof(leaf, [sib], root)
