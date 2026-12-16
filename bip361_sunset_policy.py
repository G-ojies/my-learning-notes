"""
ChainSentry v2.1.6: BIP-361 Legacy Signature Sunset Policy Evaluator
Research Notes: Modeling Phase A (disallowing new sends to quantum-vulnerable outputs)
and Phase B (rescue-encumbered ECDSA/Schnorr spends).
"""
def evaluate_bip361_spend(output_type: str, phase: str) -> bool:
    print(f"⏳ Evaluating BIP-361 Rule | Output: {output_type} | Phase: {phase}")
    vulnerable = ("P2PK", "P2PKH_REUSED", "P2TR_KEYPATH")
    if phase == "A" and output_type in vulnerable:
        print(" -> Phase A Notice: New sends to quantum-vulnerable address type disallowed.")
        return False
    if phase == "B" and output_type in vulnerable:
        print(" -> Phase B Active: Spend requires quantum-safe rescue commitment.")
        return False
    print("✅ Output complies with current BIP-361 migration phase.")
    return True

if __name__ == "__main__":
    evaluate_bip361_spend("P2PK", "A")
    evaluate_bip361_spend("P2MR_SHRINCS", "B")
