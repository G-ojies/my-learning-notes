"""
ChainSentry v2.2.2: SHRINCS Stateful Counter & Backup Recovery Guard
Research Notes: Compact SHRINCS signatures require strict signing counters; reusing
a counter risks signature forgery. Wallets restored from backup must fall back to
stateless (5,777-byte) SHRINCS mode (BIP-363).
"""
def select_shrincs_signing_mode(wallet_restored_from_backup: bool, last_counter: int, current_counter: int) -> str:
    print(f"🔢 Checking SHRINCS State | Restored: {wallet_restored_from_backup} | Counter: {last_counter} -> {current_counter}")

    if wallet_restored_from_backup or current_counter <= last_counter:
        print("🚨 Counter Safety Trigger: Falling back to STATELESS SHRINCS (5,777 B) to prevent key forgery!")
        return "STATELESS_5777B"

    print("✅ Monotonic counter verified. Safe to use compact stateful SHRINCS signature.")
    return "STATEFUL_COMPACT"

if __name__ == "__main__":
    select_shrincs_signing_mode(wallet_restored_from_backup=False, last_counter=10, current_counter=11)
    select_shrincs_signing_mode(wallet_restored_from_backup=True, last_counter=10, current_counter=10)
