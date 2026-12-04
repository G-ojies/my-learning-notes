"""
ChainSentry v2.1.1: Post-Quantum UTXO Exposure Scanner
Research Notes: Auditing wallet UTXOs for exposed elliptic-curve public keys
(P2PK, spent/reused P2PKH/P2WPKH, and key-path P2TR outputs) ahead of 
accelerated post-quantum signature proposals.
"""
def audit_utxo_quantum_exposure(utxos: list) -> dict:
    print("⚛️ Running ChainSentry Post-Quantum UTXO Exposure Audit...")
    exposed_count = 0
    safe_hashed_count = 0
    
    for utxo in utxos:
        script_type = utxo.get("type")
        reused = utxo.get("address_reused", False)
        
        # P2PK and P2TR expose raw pubkeys directly in the scriptPubKey;
        # reused P2PKH/P2WPKH expose pubkeys on-chain from prior spends.
        if script_type in ("P2PK", "P2TR") or reused:
            print(f" ⚠️ Quantum-Exposed UTXO: {utxo['txid'][:12]}... ({script_type}, reused={reused})")
            exposed_count += 1
        else:
            safe_hashed_count += 1
            
    print(f" -> Unexposed Hash-Locked UTXOs: {safe_hashed_count}")
    print(f" -> Raw Pubkey Exposed UTXOs: {exposed_count}")
    print("✅ Post-quantum exposure profile generated!")
    return {"exposed": exposed_count, "hashed_safe": safe_hashed_count}

if __name__ == "__main__":
    sample_utxos = [
        {"txid": "a1b2c3d4e5f67890", "type": "P2WPKH", "address_reused": False},
        {"txid": "f0e1d2c3b4a59687", "type": "P2TR", "address_reused": False},
        {"txid": "9988776655443322", "type": "P2WPKH", "address_reused": True},
    ]
    audit_utxo_quantum_exposure(sample_utxos)
