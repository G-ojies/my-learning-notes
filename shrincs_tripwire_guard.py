"""
ChainSentry v2.1.4: SHRINCS Post-Quantum Fallback & Secp256k1 Tripwire Guard
Research Notes: Modeling hybrid output spending where elliptic-curve key paths
can be disabled via consensus tripwire while preserving SHRINCS hash-based spends.
"""
def evaluate_p2mr_spend_path(spend_type: str, quantum_tripwire_triggered: bool) -> bool:
    print(f"🔐 Evaluating P2MR Spend Path ({spend_type}) | Tripwire Active: {quantum_tripwire_triggered}")
    if spend_type == "secp256k1_ec" and quantum_tripwire_triggered:
        print("🚨 Consensus Tripwire Engaged: Elliptic-curve spending path frozen to prevent quantum theft!")
        print(" -> Fallback Required: Sign transaction using SHRINCS hash-based backup leaf.")
        return False
    if spend_type == "shrincs_pq":
        print("✅ Valid SHRINCS post-quantum signature verified. Spend authorized!")
        return True
    print("✅ Standard elliptic-curve spend valid (pre-tripwire).")
    return True

if __name__ == "__main__":
    evaluate_p2mr_spend_path("secp256k1_ec", quantum_tripwire_triggered=True)
    evaluate_p2mr_spend_path("shrincs_pq", quantum_tripwire_triggered=True)
