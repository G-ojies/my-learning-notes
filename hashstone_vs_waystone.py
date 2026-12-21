"""
ChainSentry v2.1.8: Hashstone vs. Waystone Architecture Comparator (Dec 21, 2026)
Research Notes: Comparing James O'Beirne's Hashstone proposal (preserving native
secp256k1 signing on new address types) against Pieter Wuille's revised Waystone design.
"""
def compare_pqc_proposals(require_native_secp256k1_only: bool) -> str:
    print("⚖️ Evaluating Post-Quantum Proposal Compatibility...")
    if require_native_secp256k1_only:
        print(" -> Recommendation: Hashstone (preserves traditional secp256k1 signing ergonomics).")
        return "Hashstone"
    print(" -> Recommendation: Waystone (hybrid ECC + optional SHRINCS hash-based backup).")
    return "Waystone"

if __name__ == "__main__":
    compare_pqc_proposals(require_native_secp256k1_only=True)
    compare_pqc_proposals(require_native_secp256k1_only=False)
