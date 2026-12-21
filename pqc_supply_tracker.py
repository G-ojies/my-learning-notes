"""
ChainSentry v2.1.9: Quantum-Exposed Supply Migration Tracker
Research Notes: Logging December 2026 on-chain migration trends as dormant
wallets move off exposed public-key outputs ahead of BIP draft deadlines.
"""
EXPOSED_SUPPLY_SNAPSHOTS = [
    {"date": "2026-12-13", "exposed_pct": 31.6, "source": "CryptoQuant"},
    {"date": "2026-12-20", "exposed_pct": 27.9, "source": "On-Chain Migration Report"},
]

def print_migration_delta():
    start = EXPOSED_SUPPLY_SNAPSHOTS[0]
    latest = EXPOSED_SUPPLY_SNAPSHOTS[-1]
    delta = round(latest["exposed_pct"] - start["exposed_pct"], 2)
    print(f"📉 Exposed Supply Change ({start['date']} -> {latest['date']}): {delta}% ({latest['exposed_pct']}% remaining)")

if __name__ == "__main__":
    print_migration_delta()
