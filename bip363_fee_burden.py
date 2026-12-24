"""
ChainSentry v2.2.2: BIP-363 (SHRINCS) Small-Holder Fee Burden Estimator
Research Notes: Evaluating the economic impact of quantum-resistant signature sizes
(e.g., 5,777-byte stateless SHRINCS) on low-value UTXOs, flagging outputs where fees
exceed 1% or approach the Dec 2026 7% benchmark on ~$20 balances.
"""
def assess_utxo_pqc_viability(utxo_value_usd: float, est_tx_fee_usd: float) -> dict:
    fee_pct = round((est_tx_fee_usd / utxo_value_usd) * 100, 2) if utxo_value_usd > 0 else 100.0
    print(f"💸 UTXO Value: ${utxo_value_usd:.2f} | Est. PQC Spend Fee: ${est_tx_fee_usd:.2f} ({fee_pct}%)")

    if fee_pct >= 7.0:
        print("🚨 Dust Warning: Quantum-safe spend exceeds 7% value threshold. Consider consolidating pre-migration.")
        status = "CRITICAL_BURDEN"
    elif fee_pct > 1.0:
        print("⚠️ Caution: Fee exceeds 1% of output value.")
        status = "HIGH_FEE"
    else:
        print("✅ Output value comfortably absorbs BIP-363 SHRINCS fee overhead.")
        status = "VIABLE"

    return {"fee_pct": fee_pct, "status": status}

if __name__ == "__main__":
    assess_utxo_pqc_viability(20.00, 1.40)    # 7.0% burden
    assess_utxo_pqc_viability(500.00, 1.40)   # 0.28% burden
